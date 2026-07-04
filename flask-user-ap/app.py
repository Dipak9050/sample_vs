from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory storage
users = []
next_id = 1


# GET all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200


# GET single user
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    for user in users:
        if user["id"] == user_id:
            return jsonify(user), 200
    return jsonify({"message": "User not found"}), 404


# POST create user
@app.route('/users', methods=['POST'])
def create_user():
    global next_id
    data = request.json
    
    if not data or "name" not in data or "email" not in data:
        return jsonify({"message": "Invalid data"}), 400
    
    new_user = {
        "id": next_id,
        "name": data["name"],
        "email": data["email"]
    }
    
    users.append(new_user)
    next_id += 1
    
    return jsonify(new_user), 201


# PUT update user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.json
    for user in users:
        if user["id"] == user_id:
            user["name"] = data.get("name", user["name"])
            user["email"] = data.get("email", user["email"])
            return jsonify(user), 200
    return jsonify({"message": "User not found"}), 404


# DELETE user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    for user in users:
        if user["id"] == user_id:
            users.remove(user)
            return jsonify({"message": "User deleted"}), 200
    return jsonify({"message": "User not found"}), 404


if __name__ == '__main__':
    app.run(debug=True)






