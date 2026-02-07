from flask import Blueprint, request, jsonify, session
from werkzeug.security import generate_password_hash, check_password_hash
from model import read_db, write_db

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json
    db = read_db()

    for u in db["users"]:
        if u["username"] == data["username"]:
            return jsonify({"message": "User exists"}), 400

    user = {
        "id": len(db["users"]) + 1,
        "username": data["username"],
        "password": generate_password_hash(data["password"])
    }

    db["users"].append(user)
    write_db(db)
    return jsonify({"message": "Registered"}), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    db = read_db()

    for u in db["users"]:
        if u["username"] == data["username"] and check_password_hash(u["password"], data["password"]):
            session["user_id"] = u["id"]
            return jsonify({"message": "Logged in"})

    return jsonify({"message": "Invalid"}), 401


@auth_bp.route("/logout")
def logout():
    session.clear()
    return jsonify({"message": "Logged out"})
