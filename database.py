from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017"
client = MongoClient(MONGO_URI)
db = client.agentcourt

contracts_collection = db.contracts
disputes_collection = db.disputes
