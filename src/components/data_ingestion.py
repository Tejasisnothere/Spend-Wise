from pymongo import MongoClient
from bson.objectid import ObjectId
from fastapi import FastAPI
from pydantic import BaseModel
from src.logger import logging
from src.exception import CustomException
import sys
import pandas as pd
import os
from src.components.data_checks import dataChecks

logging.info("App started")

BASE_DIR = os.getcwd()   
DATA_DIR = os.path.join(BASE_DIR, "data", "raw")  
os.makedirs(DATA_DIR, exist_ok=True)

try:

    client = MongoClient("mongodb+srv://tejaskadam209_db_user:Tjtk2004@cluster0.1jsimeq.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
    logging.info("Mongo db collections connected")  

except Exception as e:
    logging.info("Mongo db cant be connected")
    raise CustomException(e, sys)



class UserRequest(BaseModel):
    user_id: str



db = client["spend"]



wallet = db["wallet"]
transactions = db["transactions"]
wishlist = db["wishlist"]



    

@app.post("/getExpenses")
def getExpenses(request: UserRequest):
    logging.info("Post request recieved")
    try:

        user_obj_id = ObjectId(request.user_id) 
        logging.info("valid user id")
        
        wish_df = pd.DataFrame({
            "name":[],
            "date":[],
            "amt":[],
        })

        trans_df = pd.DataFrame({
            "name":[],
            "date":[],
            "amt":[],
            "category":[],
            "status":[],
            "dueDate":[]
        })

        wallet_df = pd.DataFrame({
            "salary":[],
            "salaryDue":[],
            "rentDue":[],
            "grocery":[],
            "funds":[],
            "rent":[]

        })

        
        wallet_csv = os.path.join(DATA_DIR, "wallet.csv")
        transactions_csv = os.path.join(DATA_DIR, "transactions.csv")
        wishlist_csv = os.path.join(DATA_DIR, "wishlist.csv")

        logging.info("raw dataset paths valid")


        for doc in wallet.find({"user_id": user_obj_id}):
            newrow = pd.DataFrame([
                {
                    "salary":doc['salary'],
                    "salaryDue":doc['salaryDue'],
                    "rentDue":doc['rentDue'],
                    "grocery":doc['grocery'],
                    "funds":doc['funds'],
                    "rent":doc['rent']
                }
            ])

            wallet_df = pd.concat([wallet_df, newrow],ignore_index=True)
        
        wallet_df.to_csv(wallet_csv)

        logging.info("raw wallet df saved")


        for doc in transactions.find({"user_id": user_obj_id}):
            newrow = pd.DataFrame([
                {
                    "name":doc["name"],
                    "date":doc["date"],
                    "amt":doc["amt"],
                    "category":doc["category"],
                    "status":doc["status"],
                    "dueDate":doc["dueDate"]
                }
            ])
            trans_df = pd.concat([trans_df, newrow],ignore_index=True)
        
        trans_df.to_csv(transactions_csv)

        logging.info("raw transactions df saved")


        for doc in wishlist.find({"user_id": user_obj_id}):
            newrow = pd.DataFrame([
                {
                    "name":doc["name"],
                    "date":doc["date"],
                    "amt":doc["amt"],

                }
            ])
            wish_df = pd.concat([wish_df, newrow], ignore_index=True)
        
        wish_df.to_csv(wishlist_csv)

        logging.info("raw wish df saved")
        

    except Exception as e:
        raise CustomException(e,sys)
    


@app.post("/predict")
def getPrediction():
    pass





@app.post("/graph")
def getGraph():
    pass
        











