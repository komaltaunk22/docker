from flask import Flask, request
import os
from dotenv import load_dotenv
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

load_dotenv()

app = Flask(__name__)

# MongoDB setup
uri = os.getenv("MONGO_URI")
client = MongoClient(uri, server_api=ServerApi('1'))
db = client['test']
collection = db['data']

@app.route('/save', methods=['POST'])
def save_data():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return "<h3>Error: Missing username or password</h3>"

    res = collection.insert_one({"username": username, "password": password})
    if res.inserted_id:
        return f"<h3>Success! Username {username} saved.</h3>"
    else:
        return "<h3>❌ Error saving to database.</h3>"

if __name__ == '__main__':
    app.run(port=8000, debug=True)
