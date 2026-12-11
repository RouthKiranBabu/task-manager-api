from config.settings import MAX_TASKS_PER_USER
from models.task import Task
from services.auth_service import verify_token
from utils.validators import validate_task_title, validate_status

_TASKS_DB: list[Task] = []


def create_user_task(token: str, title: str) -> dict:
    user = verify_token(token)
    if not user:
        raise PermissionError("Unauthorized user")

    if not validate_task_title(title):
        raise ValueError("Task title must be between 3 and 100 characters")

    user_tasks = [t for t in _TASKS_DB if t.owner_id == user.user_id]
    if len(user_tasks) >= MAX_TASKS_PER_USER:
        raise RuntimeError("Maximum task limit reached")

    new_task = Task(task_id=len(_TASKS_DB) + 1, title=title.strip(), owner_id=user.user_id)
    _TASKS_DB.append(new_task)
    return new_task.to_dict()


def update_task_status(task_id: int, new_status: str) -> dict:
    if not validate_status(new_status):
        raise ValueError(f"Unsupported status: {new_status}")

    for task in _TASKS_DB:
        if task.task_id == task_id:
            task.status = new_status
            return task.to_dict()

    raise LookupError(f"Task {task_id} not found")
