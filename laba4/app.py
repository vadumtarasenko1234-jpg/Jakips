import json
import sqlite3
from pathlib import Path

from flask import Flask, current_app, g, jsonify, request


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


def init_db():
    with sqlite3.connect(current_app.config["DATABASE"]) as db:
        db.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL
            )
            """
        )


def get_tasks():
    rows = get_db().execute(
        "SELECT id, title FROM tasks ORDER BY id"
    ).fetchall()
    return [dict(row) for row in rows]


def export_tasks(tasks, file_path):
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def load_tasks(file_path):
    return json.loads(Path(file_path).read_text(encoding="utf-8"))


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(
        DATABASE=str(Path(app.instance_path) / "tasks.sqlite"),
        EXPORT_FILE=str(Path(app.instance_path) / "tasks.json"),
    )
    if test_config:
        app.config.update(test_config)

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    init_db_context = app.app_context()
    with init_db_context:
        init_db()

    @app.teardown_appcontext
    def close_db(_error=None):
        db = g.pop("db", None)
        if db is not None:
            db.close()

    @app.get("/tasks")
    def list_tasks():
        return jsonify(get_tasks())

    @app.post("/tasks")
    def create_task():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify(error="Request body must be a JSON object"), 400

        title = data.get("title")
        if not isinstance(title, str) or not title.strip():
            return jsonify(error="A non-empty title is required"), 400

        db = get_db()
        cursor = db.execute(
            "INSERT INTO tasks (title) VALUES (?)",
            (title.strip(),),
        )
        db.commit()
        task = {"id": cursor.lastrowid, "title": title.strip()}
        export_tasks(get_tasks(), current_app.config["EXPORT_FILE"])
        return jsonify(task), 201

    @app.delete("/tasks/<int:task_id>")
    def delete_task(task_id):
        db = get_db()
        cursor = db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        if cursor.rowcount == 0:
            db.rollback()
            return jsonify(error="Task not found"), 404

        db.commit()
        tasks = get_tasks()
        export_tasks(tasks, current_app.config["EXPORT_FILE"])
        return jsonify(tasks)

    return app


if __name__ == "__main__":  # pragma: no cover
    create_app().run(debug=True)
