from config.settings import ALLOWED_STATUSES


def validate_task_title(title: str) -> bool:
    if not title or not isinstance(title, str):
        return False
    return 3 <= len(title.strip()) <= 100


def validate_status(status: str) -> bool:
    return status in ALLOWED_STATUSES
