from datetime import datetime
from config.settings import ALLOWED_STATUSES


class User:
    def __init__(self, user_id: int, username: str, role: str = "member"):
        self.user_id = user_id
        self.username = username
        self.role = role


class Task:
    def __init__(self, task_id: int, title: str, owner_id: int, status: str = "pending"):
        if status not in ALLOWED_STATUSES:
            raise ValueError(f"Invalid status: {status}")
        self.task_id = task_id
        self.title = title
        self.owner_id = owner_id
        self.status = status
        self.created_at = datetime.utcnow().isoformat()

    def to_dict(self) -> dict:
        return {
            "task_id": self.task_id,
            "title": self.title,
            "owner_id": self.owner_id,
            "status": self.status,
            "created_at": self.created_at,
        }
