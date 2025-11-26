from flask import Flask, request, jsonify
from pymongo import MongoClient
import json, os, time

MONGO_HOST = "mongo"
MONGO_PORT = 27017

app = Flask(__name__)

client = MongoClient(MONGO_HOST, MONGO_PORT)
db = client["bruteforce"]
users_col = db["users"]

if users_col.count_documents({}) == 0:
    with open("users.json") as f:
        for user in json.load(f):
            users_col.insert_one(user)

@app.route('/')
def index():
    return "<h2>Welcome to the Brute-Force Lab 🧠</h2><p>POST to /login with JSON {username, password}</p>"

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json(force=True)
    user = users_col.find_one({"username": data.get("username")})
    if user and user["password"] == data.get("password"):
        return jsonify({"message": "Login successful"}), 200
    time.sleep(0.1)
    return jsonify({"message": "Invalid credentials"}), 401

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
