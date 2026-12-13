# Данные и воспроизведение

[Вернуться к проекту](../README.md) · [Релиз данных](https://github.com/alexsadnr/eurotender-ml/releases/tag/data-2026-12-13) · [Размеры и SHA-256](assets.json)

## Что скачивать

| Задача | Входные файлы |
| --- | --- |
| Повторить анализ ошибок | [Готовый срез прогнозов](stage4_ap_inputs.parquet) из репозитория. В Colab ноутбук скачивает его сам |
| Переобучить ансамбль или пересчитать объяснения | Основной набор из релиза, около 99 МБ |
| Пересобрать модельную таблицу из исходных выгрузок | Полный набор из релиза, 18 файлов объёмом 3,13 ГБ |

Из корня репозитория запустите загрузку основного набора.

```bash
python data/download.py --dest downloads
```

Добавьте `--all` для пересборки модельной таблицы. Скрипт проверяет SHA-256 и повторно использует уже загруженные файлы.

## Подготовка в Colab

```python
!git clone -q https://github.com/alexsadnr/eurotender-ml.git /content/eurotender-ml
%pip install -q -r /content/eurotender-ml/requirements.txt
!python /content/eurotender-ml/data/download.py --dest /content/eurotender-data
```

### Итоговая оценка

В [ML_Feat.ipynb](../ML_Feat.ipynb) замените вызов `drive.mount` и прежнее определение `folder` на `folder = Path("/content/eurotender-data")`. Выполните присоединение страновых таблиц и подготовку категорий. Загрузите `best_features_by_model.csv` в разделе подбора гиперпараметров и запустите ячейку Optuna с `use_saved_studies = True`. Она прочитает сохранённые исследования из `outputs/optuna_full_trials.log`. Затем выполните раздел «Финальная оценка на test». Две ячейки со стекингом нужны для воспроизведения таблицы сравнения на `val`.

### Интерпретация

В [vlad_interpretation.ipynb](../vlad_interpretation.ipynb) перед загрузкой данных задайте `%env TED_ARCHIVE_DIR=/content/eurotender-data`. Выполните подготовку признаков до раздела «Перебор признаков», затем загрузку [конфига моделей](../model_config.json) и обучение в разделе «Интерпретация моделей». После этого последнюю ячейку LIME для LightGBM можно выполнить отдельно. На проверенном примере локальный R² LIME составил 0,298. В исходных локальных SHAP-графиках CatBoost и LightGBM позиции строк взяты из разных таблиц, поэтому эти графики требуют сверки с исходными извещениями.

### Пересборка данных

В команде загрузки добавьте `--all`. В [eurotender_team.ipynb](../eurotender_team.ipynb) укажите `ARCHIVE = Path("/content/eurotender-data")` в ячейке импорта. Ноутбук формирует `team_training.parquet`, который используют последующие этапы.

## Файлы для моделирования и интерпретации

| Загрузка | Для чего нужна |
| --- | --- |
| [team_training.parquet](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/team_training.parquet) | 661 991 размеченное извещение, признаки и готовое разбиение |
| [best_features_by_model.csv](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/best_features_by_model.csv) | Итоговые признаки CatBoost, XGBoost и LightGBM |
| [outputs/optuna_full_trials.log](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/optuna_full_trials.log) | Журнал завершённых исследований Optuna для `ML_Feat.ipynb` |
| [eqi_cati_country_2010_2024.csv](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/eqi_cati_country_2010_2024.csv) | Страновой EQI |
| [eqi_regional_survey_2024.csv](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/eqi_regional_survey_2024.csv) | Региональный EQI |
| [eurobarometer_business_2022_2026.csv](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/eurobarometer_business_2022_2026.csv) | Eurobarometer |
| [qog_standard_ts_wdi_15.csv](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/qog_standard_ts_wdi_15.csv) | QoG и World Development Indicators |
| [single_market_scoreboard.csv](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/single_market_scoreboard.csv) | Single Market Scoreboard |
| [wgi_2026_five_scores.csv](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/wgi_2026_five_scores.csv) | Worldwide Governance Indicators |
| [model_config.json](../model_config.json) | Параметры, порядок признаков и число деревьев для ноутбука Влада |

`model_config.json` собран по сохранённому выводу сравнения моделей, выбранным наборам признаков и журналу Optuna. Для CatBoost, XGBoost и LightGBM использованы 943, 2628 и 1253 дерева соответственно.

## Воспроизведение сборки модельной таблицы

Этот этап нужен для пересборки `team_training.parquet` в `eurotender_team.ipynb`.

| Загрузка | Содержимое |
| --- | --- |
| [ted_notices.parquet](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/ted_notices.parquet) | Извещения TED |
| [ted_ml_features.parquet](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/ted_ml_features.parquet) | Исходные признаки для модели |
| [ted_changes.parquet](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/ted_changes.parquet) | Исправления |
| [ted_change_chains.parquet](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/ted_change_chains.parquet) | Связи между извещениями и исправлениями |
| [eurotender_f_tfidf.parquet](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/eurotender_f_tfidf.parquet) | Таблица для EDA |
| [team_anomalies.parquet](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/team_anomalies.parquet) | Флаги аномалий |
| [ted_ml_scope.json](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/ted_ml_scope.json) | Границы выгрузки TED |
| [MANIFEST.json](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/MANIFEST.json) | Указатель файлов внутри архивных частей |
| [03-enrichment-020.tar.zst](https://github.com/alexsadnr/eurotender-ml/releases/download/data-2026-12-13/03-enrichment-020.tar.zst) | Архивная часть с таблицей лотов |

Релиз охватывает файлы, перечисленные выше. В прежней папке Drive также находятся промежуточные выгрузки и исходные XML-архивы за пределами этого списка.

## Анализ качества по группам

Ноутбук [part4_ap.ipynb](../part4_ap.ipynb) использует [stage4_ap_inputs.parquet](stage4_ap_inputs.parquet)
из репозитория. Это восемь столбцов исходной таблицы `selected_features.parquet`, включая готовый скор ансамбля, разбиение и метку. Все 661 991 строки сохранены в исходном порядке.
