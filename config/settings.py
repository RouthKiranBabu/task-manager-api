import os

APP_NAME = "TaskManagerAPI"
DEBUG_MODE = True
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-12345")
MAX_TASKS_PER_USER = 50
ALLOWED_STATUSES = ["pending", "in_progress", "completed"]
