from flask import Flask, request, jsonify

# Create the Flask app
app = Flask(__name__)

# In-memory data store (Dictionary)
users = {}

# ------------------- ROUTES -------------------

# Home route - just to check if server is running
@app.route("/")
def home():
    return "Flask User API is running!"

# GET all users
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users), 200

# GET single user by username
@app.route("/users/<string:username>", methods=["GET"])
def get_user(username):
    user = users.get(username)
    if user:
        return jsonify(user), 200
    return jsonify({"error": "User not found"}), 404

# POST create a new user
@app.route("/users", methods=["POST"])
def create_user():
    data = request.json  # Get JSON data from request body
    username = data.get("username")

    if not username:
        return jsonify({"error": "Username is required"}), 400

    if username in users:
        return jsonify({"error": "User already exists"}), 400

    users[username] = data
    return jsonify({"message": "User created"}), 201

# PUT update an existing user
@app.route("/users/<string:username>", methods=["PUT"])
def update_user(username):
    if username not in users:
        return jsonify({"error": "User not found"}), 404

    data = request.json
    users[username] = data
    return jsonify({"message": "User updated"}), 200

# DELETE a user
@app.route("/users/<string:username>", methods=["DELETE"])
def delete_user(username):
    if username in users:
        del users[username]
        return jsonify({"message": "User deleted"}), 200
    return jsonify({"error": "User not found"}), 404

# ------------------- MAIN ENTRY -------------------
if __name__ == "__main__":
    # debug=True -> Auto reload server on code changes
    app.run(debug=True)




