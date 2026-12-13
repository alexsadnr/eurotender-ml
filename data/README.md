# Данные и загрузки

Файлы находятся в командном архиве на Google Drive. Для запуска из Colab добавьте ярлык на архив в «Мой диск». Если сохраняете файлы в другую папку, укажите её в переменной `folder` для моделирования или `ARCHIVE` для сборки датасета. [Открыть архив «Евротендер — архив 2026-11-23»](https://drive.google.com/drive/folders/1OmIWConcX-dBenELlvT_LGr0CGjIawX6)

## Моделирование и интерпретация

| Загрузка | Для чего нужна |
| --- | --- |
| [team_training.parquet](https://drive.google.com/file/d/1Rr89ihE-EEcoZR0DvsqN3EqGWbaGlIpN/view) | 661 991 размеченное извещение, признаки и готовое разбиение |
| [best_features_by_model.csv](https://drive.google.com/file/d/1850oso4kkeo_0YsF4_9nv1XPIq0aLF0G/view) | Итоговые признаки CatBoost, XGBoost и LightGBM |
| [outputs/optuna_full_trials.log](https://drive.google.com/file/d/1BHpLNWrp6ZcuUSgx8lzV5RLERTnybb15/view) | Журнал завершённых исследований Optuna для `ML_Feat.ipynb` |
| [eqi_cati_country_2010_2024.csv](https://drive.google.com/file/d/1G5r67qtySAENLLuWfeiIsCwB0P8WmtWD/view) | Страновой EQI |
| [eqi_regional_survey_2024.csv](https://drive.google.com/file/d/1dTdvWOeo0ISWw2Yo2YkRYG3RIaOmf-oz/view) | Региональный EQI |
| [eurobarometer_business_2022_2026.csv](https://drive.google.com/file/d/19WFVxImZDnM6rtWmmXyO8vRb61w5ktAL/view) | Eurobarometer |
| [qog_standard_ts_wdi_15.csv](https://drive.google.com/file/d/1I6pPPUFnQfxVK2Fd8ccRBaV3USR6J1SK/view) | QoG и World Development Indicators |
| [single_market_scoreboard.csv](https://drive.google.com/file/d/1-dGbJb9GANq0HfRJIUM27qvcjRhMfXoE/view) | Single Market Scoreboard |
| [wgi_2026_five_scores.csv](https://drive.google.com/file/d/1Nw8I-EGmCpWfF2uacdGyr-81T25BFLHG/view) | Worldwide Governance Indicators |
| [model_config.json](../model_config.json) | Параметры, порядок признаков и число деревьев для ноутбука Влада |

`model_config.json` собран по сохранённому выводу сравнения моделей, выбранным наборам признаков и журналу Optuna. Для CatBoost, XGBoost и LightGBM использованы 943, 2628 и 1253 дерева соответственно.

## Воспроизведение сборки модельной таблицы

Этот этап нужен для пересборки `team_training.parquet` в `eurotender_team.ipynb`.

| Загрузка | Содержимое |
| --- | --- |
| [ted_notices.parquet](https://drive.google.com/file/d/1aUZn-ewwEo9fSPnnrB1S8bbermFNTfPF/view) | Извещения TED |
| [ted_ml_features.parquet](https://drive.google.com/file/d/1j2-8O7nPlum8tNLVlLG551WbH8b9qnot/view) | Исходные признаки для модели |
| [ted_changes.parquet](https://drive.google.com/file/d/13wnCKYgIHlZqmwF3XJprE2du-R5rPkO0/view) | Исправления |
| [ted_change_chains.parquet](https://drive.google.com/file/d/12BJPhCUyae7IeWBVlNjQwQGNYNwHp3--/view) | Связи между извещениями и исправлениями |
| [eurotender_f_tfidf.parquet](https://drive.google.com/file/d/1coZIjBEjoUe6yqRXv5Sk2o3BaCZuaVrJ/view) | Таблица для EDA |
| [team_anomalies.parquet](https://drive.google.com/file/d/108oIlFsQl180QeQmP-9draAAAYj-giUj/view) | Флаги аномалий |
| [ted_ml_scope.json](https://drive.google.com/file/d/1yQVmubj6pGJS4xfSUgBpetTYM3nB3e4D/view) | Границы выгрузки TED |
| [MANIFEST.json](https://drive.google.com/file/d/1VjkJq086qa3JmuemCyjKAn280x5YbU10/view) | Указатель файлов внутри архивных частей |
| [03-enrichment-020.tar.zst](https://drive.google.com/file/d/1Wcadm5EBp0uRz6I5_E3k0Nm7LkWnFcQO/view) | Архивная часть с таблицей лотов |
