class Task:
    def __init__(self, title, priority, completed=False, task_id=None):
        self.task_id = task_id
        self.title = title
        self.priority = priority
        self.completed = completed

    def mark_complete(self):
        self.completed = True