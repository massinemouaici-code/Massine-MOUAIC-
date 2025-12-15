from pymongo import MongoClient


class EnregistreurDB:
    def __init__(self, db_name="maison_intelligente"):
        self.client = MongoClient("mongodb://localhost:27017/")
        self.db = self.client[db_name]
        self.collection = self.db["mesures"]

    def inserer_mesure(self, data):
        self.collection.insert_one(data)
