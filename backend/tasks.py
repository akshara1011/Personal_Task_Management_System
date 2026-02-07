from flask import Blueprint, request, jsonify, session
from model import read_db, write_db

tasks_bp = Blueprint("tasks", __name__)

def logged_in():
    return "user_id" in session

@tasks_bp.route("/tasks", methods=["GET"])
def get_tasks():
    if not logged_in():
        return jsonify({"message": "Unauthorized"}), 401

    db = read_db()
    tasks = [t for t in db["tasks"] if t["user_id"] == session["user_id"]]
    return jsonify(tasks)


@tasks_bp.route("/tasks", methods=["POST"])
def add_task():
    if not logged_in():
        return jsonify({"message": "Unauthorized"}), 401

    data = request.json
    db = read_db()

    task = {
        "id": len(db["tasks"]) + 1,
        "title": data["title"],
        "description": data.get("description", ""),
        "category": data.get("category", "Inbox"),
        "completed": False,
        "user_id": session["user_id"]
    }

    db["tasks"].append(task)
    write_db(db)
    return jsonify(task), 201


@tasks_bp.route("/tasks/<int:id>", methods=["PUT"])
def update_task(id):
    if not logged_in():
        return jsonify({"message": "Unauthorized"}), 401

    data = request.json
    db = read_db()

    for t in db["tasks"]:
        if t["id"] == id and t["user_id"] == session["user_id"]:
            t["title"] = data["title"]
            t["description"] = data.get("description", "")
            t["category"] = data.get("category", t["category"])
            write_db(db)
            return jsonify({"message": "Updated"})

    return jsonify({"message": "Not found"}), 404


@tasks_bp.route("/tasks/<int:id>", methods=["DELETE"])
def delete_task(id):
    if not logged_in():
        return jsonify({"message": "Unauthorized"}), 401

    db = read_db()
    db["tasks"] = [t for t in db["tasks"] if not (t["id"] == id and t["user_id"] == session["user_id"])]
    write_db(db)
    return jsonify({"message": "Deleted"})


@tasks_bp.route("/tasks/<int:id>/complete", methods=["PUT"])
def toggle_complete(id):
    if not logged_in():
        return jsonify({"message": "Unauthorized"}), 401

    db = read_db()
    for t in db["tasks"]:
        if t["id"] == id and t["user_id"] == session["user_id"]:
            t["completed"] = not t["completed"]
            write_db(db)
            return jsonify({"message": "Toggled"})

    return jsonify({"message": "Not found"}), 404
