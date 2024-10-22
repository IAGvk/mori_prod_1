from pymongo import MongoClient
from datetime import datetime

class OutputModel:
    def __init__(self, userId, InputId, aiUse, opportunities, techEnablement, ppt, result, shortTable, table, linkedAiVlaues ):
        self.userId = userId
        self.inputId = inputId
        self.aiUse = aiUse
        self.opportunities = opportunities
        self.techEnablement = techEnablement
        self.ppt = ppt
        self.result = result
        self.shortTable = shortTable
        self.table = table
        self.linkedAiVlaues = linked_ai_vlaues
        self.created_at = datetime.now()  # Default to current date and time
        self.updated_at = datetime.now()  # Default to current date and time

    def to_dict(self):
        return {
            "userId" :self.userId,
            "inputId" :self.inputId,
            "aiUse" :self.aiUse,
            "opportunities" :self.opportunities,
            "techEnablement":self.techEnablement,
            "ppt" :self.ppt,
            "result" :self.result,
            "shortTable" :self.shortTable,
            "table" :self.table,
            "linkedAiVlaues" :self.linkedAiVlaues,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
