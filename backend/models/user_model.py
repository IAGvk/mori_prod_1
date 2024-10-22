from pymongo import MongoClient
from datetime import datetime

class UserModel:
    def __init__(self, username, email, password):
        self.username = username
        self.email = email
        self.password = password
        self.created_at = datetime.now()  # Default to current date and time
        self.updated_at = datetime.now()  # Default to current date and time

    def to_dict(self):
        return {
            "username": self.username,
            "email": self.email,
            "password": self.password,  # Ensure to hash this before saving
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
