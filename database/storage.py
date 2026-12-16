import os
import sqlite3


class SQLiteStorage:
    def __init__(self, db_path):
        parent_dir = os.path.dirname(db_path)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)

        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self._create_table()

    def _create_table(self):
        with self.conn:
            self.conn.execute(
                """
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    priority TEXT NOT NULL,
                    completed INTEGER NOT NULL DEFAULT 0
                )
                """
            )

    def insert_task(self, task):
        with self.conn:
            cursor = self.conn.execute(
                "INSERT INTO tasks (title, priority, completed) VALUES (?, ?, ?)",
                (task.title, task.priority, int(task.completed)),
            )
            task.task_id = cursor.lastrowid
        return task