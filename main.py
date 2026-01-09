from flask import Flask, request, jsonify

app = Flask(__name__)

users = {1: "Alice", 2: "Bob", 3: "Charlie"}

@app.route("/<int:user_id>", methods=["PUT"])
def update_user_profile_by_id(user_id: int):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    data = request.get_json(silent=True)  # не падаем, если нет json
    if not data or "name" not in data:
        return jsonify({"error": "Validation error", "message": "Field 'name' is required"}), 400

    new_name = data["name"]
    if not isinstance(new_name, str) or not new_name.strip():
        return jsonify({"error": "Validation error", "message": "Field 'name' must be a non-empty string"}), 400

    old_name = users[user_id]
    users[user_id] = new_name.strip()

    return jsonify({"id": user_id, "old_name": old_name, "new_name": users[user_id]}), 200


if __name__ == "__main__":
    app.run(debug=True)




