from models.task import Task


class TodoService:
    def __init__(self, storage):
        self.storage = storage

    def add_task(self, title, priority):
        task = Task(title=title, priority=priority)
        self.storage.insert_task(task)
        return task