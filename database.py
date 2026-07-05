import sqlite3

from pathlib import Path


DATABASE_FILE = Path(__file__).parent / "todos.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_FILE)
    connection.row_factory = sqlite3.Row

    return connection

def create_table():
    connection = get_connection()

    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0
        )
        """
    )

    connection.commit()
    connection.close()

def add_todo(title: str, completed: bool = False):
    connection = get_connection()

    cursor = connection.execute(
        """
        INSERT INTO todos (title, completed)
        VALUES (?, ?)
        """,
        (title, int(completed))
    )

    connection.commit()

    todo_id = cursor.lastrowid

    connection.close()

    return todo_id

def get_all_todos():
    connection = get_connection()

    rows = connection.execute(
        """
        SELECT id, title, completed
        FROM todos
        ORDER BY id
        """
    ).fetchall()

    connection.close()

    todos = []

    for row in rows:
        todo = {
            "id": row["id"],
            "title": row["title"],
            "completed": bool(row["completed"])
        }

        todos.append(todo)

    return todos

def get_todo_by_id(todo_id: int):
    connection = get_connection()

    row = connection.execute(
        """
        SELECT id, title, completed
        FROM todos
        WHERE id = ?
        """,
        (todo_id,)
    ).fetchone()

    connection.close()

    if row is None:
        return None

    return {
        "id": row["id"],
        "title": row["title"],
        "completed": bool(row["completed"])
    }

def update_todo(todo_id: int, title: str, completed: bool):
    connection = get_connection()

    cursor = connection.execute(
        """
        UPDATE todos
        SET title = ?, completed = ?
        WHERE id = ?
        """,
        (title, int(completed), todo_id)
    )

    connection.commit()

    updated = cursor.rowcount > 0

    connection.close()

    return updated

def delete_todo(todo_id: int):
    connection = get_connection()

    cursor = connection.execute(
        """
        DELETE FROM todos
        WHERE id = ?
        """,
        (todo_id,)
    )

    connection.commit()

    deleted = cursor.rowcount > 0

    connection.close()

    return deleted

def count_todos():
    connection = get_connection()

    row = connection.execute(
        """
        SELECT COUNT(*) AS count
        FROM todos
        """
    ).fetchone()

    connection.close()

    return row["count"]

if __name__ == "__main__":
    create_table()
    print("数据库和 todos 表已创建")