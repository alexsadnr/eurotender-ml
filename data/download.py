"""Download the pinned Eurotender inputs from the project's GitHub Release."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import quote
from urllib.request import urlopen


CHUNK_BYTES = 1024 * 1024


def digest(path):
    checksum = sha256()
    with path.open("rb") as source:
        while chunk := source.read(CHUNK_BYTES):
            checksum.update(chunk)
    return checksum.hexdigest()


def matches(path, asset):
    return path.stat().st_size == asset["bytes"] and digest(path) == asset["sha256"]


def download_asset(base_url, asset, destination):
    relative = Path(asset["path"])
    if relative.is_absolute() or ".." in relative.parts:
        raise ValueError(f"Недопустимый путь в манифесте: {relative}")
    path = destination / relative
    if path.exists():
        if not matches(path, asset):
            raise FileExistsError(f"По пути {path} уже лежит файл с другой контрольной суммой")
        print(f"Проверен {relative}", flush=True)
        return

    path.parent.mkdir(parents=True, exist_ok=True)
    url = base_url + quote(asset["asset"], safe="")
    print(f"Скачиваю {relative} ({asset['bytes']:,} байт)", flush=True)
    temporary = None
    try:
        with NamedTemporaryFile(dir=path.parent, prefix=f".{path.name}.", delete=False) as target:
            temporary = Path(target.name)
            checksum = sha256()
            written = 0
            with urlopen(url, timeout=90) as source:
                while chunk := source.read(CHUNK_BYTES):
                    target.write(chunk)
                    written += len(chunk)
                    checksum.update(chunk)
        if written != asset["bytes"] or checksum.hexdigest() != asset["sha256"]:
            raise ValueError(f"Контрольная сумма или размер {relative} не совпадают с манифестом")
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    print(f"Скачан и проверен {relative}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, default=Path("downloads"), help="Папка для скачанных файлов")
    parser.add_argument("--all", action="store_true", help="Добавить входные файлы для пересборки датасета")
    args = parser.parse_args()
    manifest = json.loads(Path(__file__).with_name("assets.json").read_text(encoding="utf-8"))
    for asset in manifest["files"]:
        if args.all or asset["group"] == "model":
            download_asset(manifest["download_base"], asset, args.dest)


if __name__ == "__main__":
    main()
