from flask import Flask, request, jsonify
from google.cloud import firestore

app = Flask(__name__)
db = firestore.Client()
collection_name = "users"

@app.route('/')
def home():
    return "Firestore CRUD App on GCP!"

# Create
@app.route('/add', methods=['POST'])
def add_user():
    data = request.json
    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "Invalid data"}), 400
    doc_ref = db.collection(collection_name).document()
    doc_ref.set(data)
    return jsonify({"id": doc_ref.id, "message": "User added"}), 201

# Read
@app.route('/get/<user_id>', methods=['GET'])
def get_user(user_id):
    doc = db.collection(collection_name).document(user_id).get()
    if doc.exists:
        return jsonify(doc.to_dict()), 200
    else:
        return jsonify({"error": "User not found"}), 404

# Update
@app.route('/update/<user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.json
    db.collection(collection_name).document(user_id).update(data)
    return jsonify({"message": "User updated"}), 200

# Delete
@app.route('/delete/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    db.collection(collection_name).document(user_id).delete()
    return jsonify({"message": "User deleted"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
