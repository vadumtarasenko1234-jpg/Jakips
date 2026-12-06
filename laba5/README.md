# Лабораторна робота 5: GitHub Actions

[![Python tests](https://github.com/vadumtarasenko1234-jpg/Jakips/actions/workflows/python-tests.yml/badge.svg)](https://github.com/vadumtarasenko1234-jpg/Jakips/actions/workflows/python-tests.yml)
[![Manual and scheduled tasks](https://github.com/vadumtarasenko1234-jpg/Jakips/actions/workflows/manual.yml/badge.svg)](https://github.com/vadumtarasenko1234-jpg/Jakips/actions/workflows/manual.yml)

У репозиторії вже є лабораторна №5 з ООП у каталозі `lab 5`. Цю роботу про
GitHub Actions розміщено окремо в `laba5`, щоб не замінювати наявні матеріали.

Файли workflow зберігаються в кореневому `.github/workflows/` — це шлях, який
GitHub Actions автоматично розпізнає.

## Виконання роботи

У каталозі `.github/workflows/` налаштовано два workflow:

- `python-tests.yml` запускається після `push`, `pull_request` або вручну.
  Він має два незалежні jobs: `Unit tests (laba5)` запускає три тести для
  демонстраційного скрипту, а `Python syntax check (laba5)` перевіряє
  синтаксис Python-файлів.
- `manual.yml` запускається вручну з параметром `name` або щовівторка о
  15:17 UTC. Job привітання виконується лише для власного імені; зі значенням
  `Executer` він пропускається. Другий job виводить інформацію про запуск.

Скрипт `automation_demo.py` читає ім'я та тип тригера зі змінних середовища.
Тести перевіряють стандартне ім'я, власне ім'я та запланований запуск.

## Локальна перевірка

З кореня репозиторію виконайте:

```sh
python -m unittest discover -s laba5 -p "test_*.py" -v
python -m py_compile laba5/automation_demo.py laba5/test_automation_demo.py
```

Для ручного запуску після публікації workflow відкрийте **Actions → Manual
and scheduled tasks → Run workflow** і введіть `name`. Розклад задається в
UTC. Реальний результат кожного запуску буде доступний на вкладці **Actions**.

## Скріншоти

Успішний запуск `Python tests` у гілці `main`:

![Статус успішного запуску Python tests у main](./screenshots/python-tests.png)

Деталі запуску: обидва незалежні jobs завершилися успішно:

![Успішне завершення обох jobs](./screenshots/python-tests-jobs.png)

[Відкрити запуск на GitHub](https://github.com/vadumtarasenko1234-jpg/Jakips/actions/runs/47657811515).

Скріншоти ручного workflow зі значенням `Executer` та власним ім'ям потрібно
додати після відповідних ручних запусків `Manual and scheduled tasks` на GitHub.
