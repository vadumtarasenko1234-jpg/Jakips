# Покриття коду

У роботі використано `coverage.py`, `pytest`, `pytest-cov` та стандартний
`unittest`. Налаштування в `.coveragerc` вимірюють код із каталогу `laba3`,
враховують розгалуження, виключають тестові файли та задають мінімум 90%.
Тимчасові файли звітів і кеші ігноруються через `.gitignore`.

## Запуск тестів

Установіть залежності (або виконайте `poetry install` у цьому каталозі):

```sh
pip install coverage pytest pytest-cov
```

Запустіть обидва набори:

```sh
poetry run pytest -v
poetry run coverage erase
poetry run coverage run -m unittest discover
poetry run coverage report -m
poetry run coverage erase
poetry run coverage run -m pytest
poetry run coverage report -m
```

Окремі звіти важливі: `coverage erase` перед кожним набором не дає
змішати дані unittest та pytest. Для перевірки порога й одержання звіту
через pytest-cov виконайте:

```sh
poetry run pytest --cov=app --cov-branch --cov-report=term-missing --cov-fail-under=90
```

## Результати

Звіт `coverage report -m` показує оператори й гілки окремо. `Stmts` — кількість
операторів, `Miss` — пропущені оператори, `Branch` — переходи, `BrPart` —
частково покриті розгалуження, `Missing` — непокриті рядки/переходи.
`test_app.py` перевіряє очікувані результати для трикутника, квадрата,
прямокутника й кола та помилку для невідомої фігури. Окремий
`test_get_angles_no_assert` навмисно лише викликає властивість.

Перевірка повного набору дала `pytest: 6 passed` та `unittest: 5 tests, OK`.
Для обох наборів у `app.py`: `Stmts 12`, `Miss 0`, `Branch 6`, `BrPart 0`,
`Cover 100%`, `Missing —`. Порогова команда з `--cov-fail-under=90` також
успішна.

До додавання додаткових тестів наявний набір pytest уже виконував усі гілки
`get_angles`, тому додаткові тести не підвищили його покриття понад початкове.
Це вимірювання не дає підстав вигадувати приріст: форма та очікуване значення
мають перевірятися твердженням. Якщо запускати лише `test_get_angles_no_assert` або лише
`test_get_angles_triangle`, кожен дає 44% покриття (`Stmts 12`, `Miss 5`,
`Branch 6`, `BrPart 1`, пропущені рядки 9–14). Повний набір до змін уже
покривав усі шляхи; після додавання перевірки очікуваного значення та
unittest-набору повні звіти залишилися 100% (`Miss 0`, `BrPart 0`). Обидва
одиночні тести можуть мати однакове покриття, але лише другий гарантує
правильне значення.

Команди для такого порівняння:

```sh
poetry run pytest --cov=app --cov-branch --cov-report=term-missing --cov-fail-under=0 test_app.py::test_get_angles_no_assert
poetry run pytest --cov=app --cov-branch --cov-report=term-missing --cov-fail-under=0 test_app.py::test_get_angles_triangle
```

Line coverage показує, чи виконувався рядок принаймні раз. Branch coverage
додатково перевіряє, чи пройшли тести можливі напрями умов. Навіть 100%
покриття не доводить коректність результатів чи достатність перевірок:
тест без `assert` виконує код, але не виявляє неправильне значення.

`main()` та перевірка `__name__` позначені `pragma: no cover`, бо це точка
запуску скрипта, а не поведінка `Shape`, яку перевіряють ці тести. Логіка
фігур не виключена. `.coveragerc` також містить правило для `pragma: no cover`;
окреме виключення `if __name__ == "__main__"` не потрібне.

## Звіти для людей та CI

```sh
poetry run coverage html
poetry run coverage xml
```

HTML-звіт у `htmlcov/index.html` призначений для перегляду й навігації по
підсвічених рядках. XML-звіт `coverage.xml` — машинозчитуваний формат для CI та
сервісів аналізу покриття. Перед створенням звіту спочатку запустіть один із
наборів тестів із coverage.

GitHub Actions workflow у `../.github/workflows/coverage.yml` запускає pytest із
порогом 90%. Недосягнення порога робить перевірку невдалою, а XML-звіт
передається як артефакт workflow.