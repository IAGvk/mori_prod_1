from pymongo import MongoClient
from datetime import datetime

class InputModel:
    def __init__(self, userId, businessContext, suggestionInput, techReasoning):
        self.userId = userId
        self.businessContext = businessContext
        self.suggestionInput = suggestionInput
        self.techReasoning = techReasoning
        self.created_at = datetime.now()  # Default to current date and time
        self.updated_at = datetime.now()  # Default to current date and time

    def to_dict(self):
        return {
            "userId" : self.userId,
            "businessContext": self.businessContext,
            "suggestionInput": self.suggestionInput,
            "techReasoning": self.techReasoning,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
