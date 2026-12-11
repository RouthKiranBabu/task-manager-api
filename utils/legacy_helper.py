# NOTE: This module is intentionally unused anywhere in the project (dead code).


def calculate_completion_rate(completed: int, total: int) -> float:
    # Intentional bug: No check for total == 0 (ZeroDivisionError)
    return (completed / total) * 100


def deprecated_format_title(title: str) -> str:
    return title.lower().replace(" ", "_")
