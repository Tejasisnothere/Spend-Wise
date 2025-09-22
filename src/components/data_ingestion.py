from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")


db = client["spendwise"]
collection = db["expenses"]


spends = []
for doc in collection.find():
    spends.append(doc['amount'])


print(spends)
