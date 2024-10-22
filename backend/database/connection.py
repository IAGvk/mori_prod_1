# db_connection.py
import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get the MongoDB URI from environment variables
mongo_uri = os.getenv("MONGO_URI")

# Create a MongoDB client
client = MongoClient(mongo_uri)

# Select the database
db = client.get_default_database()  # Adjust if you want to specify the database name

def get_db():
    return db
