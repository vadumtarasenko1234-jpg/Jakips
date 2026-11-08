import json
import sqlite3

import pytest

from app import create_app, export_tasks, load_tasks


@pytest.fixture
def app(tmp_path):
    database = tmp_path / "test.sqlite"
    export_file = tmp_path / "tasks.json"
    return create_app(
        {
            "TESTING": True,
            "DATABASE": str(database),
            "EXPORT_FILE": str(export_file),
        }
    )


@pytest.fixture
def client(app):
    return app.test_client()


def read_database(app):
    with sqlite3.connect(app.config["DATABASE"]) as db:
        return db.execute(
            "SELECT id, title FROM tasks ORDER BY id"
        ).fetchall()


def test_export_and_load_empty_list(tmp_path):
    export_file = tmp_path / "nested" / "tasks.json"

    export_tasks([], export_file)

    assert json.loads(export_file.read_text(encoding="utf-8")) == []
    assert load_tasks(export_file) == []


def test_load_corrupted_json_raises(tmp_path):
    corrupted_file = tmp_path / "corrupted.json"
    corrupted_file.write_text("{invalid json", encoding="utf-8")

    with pytest.raises(json.JSONDecodeError):
        load_tasks(corrupted_file)


def test_create_task_persists_to_database_and_json(client, app):
    response = client.post("/tasks", json={"title": "Вивчити pytest"})

    assert response.status_code == 201
    task = response.get_json()
    assert task == {"id": 1, "title": "Вивчити pytest"}
    assert read_database(app) == [(1, "Вивчити pytest")]
    assert load_tasks(app.config["EXPORT_FILE"]) == [task]


def test_create_two_tasks_preserves_database_and_json_order(client, app):
    first = client.post("/tasks", json={"title": "Перше завдання"})
    second = client.post("/tasks", json={"title": "Друге завдання"})

    assert first.status_code == 201
    assert second.status_code == 201
    assert read_database(app) == [
        (1, "Перше завдання"),
        (2, "Друге завдання"),
    ]
    assert load_tasks(app.config["EXPORT_FILE"]) == [
        {"id": 1, "title": "Перше завдання"},
        {"id": 2, "title": "Друге завдання"},
    ]


@pytest.mark.parametrize(
    "payload",
    [{}, {"title": ""}, {"title": "   "}, {"title": 123}, None],
)
def test_create_task_rejects_missing_or_invalid_title(client, payload):
    if payload is None:
        response = client.post(
            "/tasks",
            data="{invalid json",
            content_type="application/json",
        )
    else:
        response = client.post("/tasks", json=payload)

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_list_tasks_returns_saved_tasks(client):
    client.post("/tasks", json={"title": "Перше"})
    client.post("/tasks", json={"title": "Друге"})

    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.get_json() == [
        {"id": 1, "title": "Перше"},
        {"id": 2, "title": "Друге"},
    ]


def test_delete_task_removes_it_from_database_and_json(client, app):
    client.post("/tasks", json={"title": "Залишити"})
    created = client.post("/tasks", json={"title": "Видалити"})
    task_id = created.get_json()["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 200
    remaining = [{"id": 1, "title": "Залишити"}]
    assert response.get_json() == remaining
    assert read_database(app) == [(1, "Залишити")]
    assert load_tasks(app.config["EXPORT_FILE"]) == remaining


def test_delete_missing_task_returns_404(client, app):
    response = client.delete("/tasks/999")

    assert response.status_code == 404
    assert response.get_json() == {"error": "Task not found"}
    assert read_database(app) == []
