# Лабораторна робота 5: GitHub Actions

Файли лабораторної: `automation_demo.py` — код, який виконує workflow, та цей
звіт. YAML-файли workflows зберігаються у кореневому
`.github/workflows/`, а не в `laba5/`: GitHub шукає активні workflows тільки
за цим шляхом. Вони запускають код із `laba5/automation_demo.py`.

У каталозі `.github/workflows/` налаштовано два workflows:

- `python-tests.yml` запускається при push, pull request і вручну. Він має два
  незалежні jobs: перевірку coverage (pytest та unittest) для `laba3` і
  інтеграційні тести Flask/SQLite для `laba4`. Coverage job завантажує
  `coverage.xml` як artifact та завершується помилкою, якщо покриття нижче 90%.
- `manual.yml` запускається вручну або щовівторка о 15:17 UTC. Ручний запуск
  приймає параметр `name`: job привітання запускається лише коли значення не
  `Executer`; для значення за замовчуванням пропускається привітання і виконується
  job із відомостями про запуск.

Два jobs з `manual.yml` запускають `python laba5/automation_demo.py`.
Скрипт читає ім'я та тип тригера зі змінних середовища; workflow сам задає
умови, за яких запускається привітання або запланована дія.

## Перевірка локально

```sh
cd laba3
pip install coverage pytest pytest-cov
python -m coverage run -m unittest discover
python -m coverage report -m
python -m pytest --cov=app --cov-branch --cov-report=term-missing --cov-report=xml --cov-fail-under=90

cd ../laba4
pip install flask pytest
python -m pytest -v
```

Локальний запуск підтверджує команди й тести, але не запускає GitHub-hosted
workflows. Після push відкрийте вкладку **Actions** у GitHub, щоб побачити
реальний статус jobs. Для ручного запуску виберіть **Manual and scheduled
tasks → Run workflow** і введіть `name`. Запланований запуск — щовівторка о
15:17 UTC; його не потрібно запускати вручну, щоб не витрачати runner minutes.
Скріншоти результатів можна зробити після виконання jobs на вкладці Actions.

Бейджі статусу двох workflows розміщені на головній сторінці репозиторію в
кореневому `README.md`.

## Локальний результат передавання

- `laba3`: 5 unittest-тестів і 6 pytest-тестів пройшли; line/branch coverage
  — 100%, вимога 90% виконана.
- `laba4`: усі 12 інтеграційних тестів пройшли.

Ці локальні результати підтверджують команди job-ів. Статус badge та скриншот
GitHub Actions з'являться після push і запуску workflows на GitHub.
