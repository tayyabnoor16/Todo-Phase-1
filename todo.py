class Task:
    def __init__(self, id, title, completed=False):
        self.id = id
        self.title = title
        self.completed = completed

    def __str__(self):
        status = "✅" if self.completed else "❌"
        return f"[{self.id}] {status} {self.title}"