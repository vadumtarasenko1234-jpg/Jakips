import pytest
from app import Shape

# Тест, який викликає функцію, але не перевіряє результат (для завдання "Чого coverage не доводить")
def test_get_angles_no_assert():
    shape = Shape("triangle")
    shape.get_angles  # Виклик є, але assert немає

def test_get_angles_triangle():
    shape = Shape("triangle")
    assert shape.get_angles == 3

# Повноцінні тести, що покривають усі інші гілки
def test_get_angles_square():
    shape = Shape("square")
    assert shape.get_angles == 4

def test_get_angles_rectangle():
    shape = Shape("rectangle")
    assert shape.get_angles == 4

def test_get_angles_circle():
    shape = Shape("circle")
    assert shape.get_angles == 0

def test_get_angles_invalid():
    shape = Shape("hexagon")
    with pytest.raises(ValueError):
        _ = shape.get_angles