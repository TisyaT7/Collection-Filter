from flask import Flask, jsonify, request
from flask_cors import CORS

PORT = 5002

app = Flask(__name__)
CORS(app)

def normalize(text):
    return text.strip().lower()

def isValidRequest(data):
    if not isinstance(data, dict):
        return False
    if not isinstance(data.get("items"), list):
        return False
    categories = data.get("categories")
    if not isinstance(categories, list) or not categories:
        return False
    return all(isinstance(category, str) for category in categories)

def filterItems(items, categories):
    wanted = {normalize(category) for category in categories}

    return [
        item for item in items
        if isinstance(item, dict)
        and isinstance(item.get("category"), str)
        and normalize(item["category"]) in wanted ]   

@app.post("/filter")
def filterRoute():
    data = request.get_json(silent=True)

    if not isValidRequest(data):
        return jsonify(error="items and categories must be provided as lists"), 400

    return jsonify(items=filterItems(data["items"], data["categories"])), 200

if __name__ == "__main__":
    app.run(port=PORT)