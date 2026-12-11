from flask import Blueprint, request, jsonify
from services.task_service import create_user_task, update_task_status

task_bp = Blueprint("tasks", __name__)


@task_bp.route("/tasks", methods=["POST"])
def handle_create_task():
    token = request.headers.get("Authorization", "")
    data = request.get_json() or {}
    try:
        result = create_user_task(token=token, title=data.get("title", ""))
        return jsonify({"success": True, "task": result}), 201
    except PermissionError as e:
        return jsonify({"success": False, "error": str(e)}), 401
    except (ValueError, RuntimeError) as e:
        return jsonify({"success": False, "error": str(e)}), 400


@task_bp.route("/tasks/<int:task_id>/status", methods=["PATCH"])
def handle_update_status(task_id: int):
    data = request.get_json() or {}
    try:
        result = update_task_status(task_id=task_id, new_status=data.get("status", ""))
        return jsonify({"success": True, "task": result}), 200
    except ValueError as e:
        return jsonify({"success": False, "error": str(e)}), 400
    except LookupError as e:
        return jsonify({"success": False, "error": str(e)}), 404
