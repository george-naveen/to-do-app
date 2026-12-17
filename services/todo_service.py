from database.storage import SQLiteStorage
from models.task import Task

DB_PATH = "data/tasks.db"


class TodoService:
    def __init__(self, storage):
        self.storage = storage

    def add_task(self, title, priority):
        clean_title = title.strip()
        task = Task(title=clean_title, priority=priority)
        self.storage.insert_task(task)


def create_task(title, priority):
    storage = SQLiteStorage(DB_PATH)
    service = TodoService(storage)
    service.add_task(title, priority)