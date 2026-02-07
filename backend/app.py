from flask import Flask, jsonify, session, request, send_from_directory
from flask_session import Session
from flask_cors import CORS
from auth import auth_bp
from tasks import tasks_bp

app = Flask(__name__, static_folder="../frontend", static_url_path="")

app.secret_key = "task_manager_secret"
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# CORS NOT needed anymore, but safe to keep
CORS(app, supports_credentials=True)

app.register_blueprint(auth_bp)
app.register_blueprint(tasks_bp)

@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")

@app.route("/<path:path>")
def static_files(path):
    return send_from_directory(app.static_folder, path)

@app.route("/me")
def me():
    if "user_id" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    from model import read_db
    db = read_db()

    for user in db["users"]:
        if user["id"] == session["user_id"]:
            return jsonify({
                "username": user["username"]
            })

    return jsonify({"error": "User not found"}), 404

from werkzeug.security import generate_password_hash, check_password_hash

@app.route("/change-password", methods=["PUT"])
def change_password():
    if "user_id" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    data = request.json
    old_password = data.get("oldPassword")
    new_password = data.get("newPassword")

    from model import read_db, write_db
    db = read_db()

    for user in db["users"]:
        if user["id"] == session["user_id"]:
            if not check_password_hash(user["password"], old_password):
                return jsonify({"error": "Old password incorrect"}), 400

            user["password"] = generate_password_hash(new_password)
            write_db(db)
            return jsonify({"message": "Password updated"})

    return jsonify({"error": "User not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
