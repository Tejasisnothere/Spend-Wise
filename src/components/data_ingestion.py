from pymongo import MongoClient
from bson.objectid import ObjectId
from fastapi import FastAPI
from pydantic import BaseModel
from src.logger import logging
from src.exception import CustomException
import sys
import pandas as pd


logging.info("App started")

app = FastAPI()

try:

    client = MongoClient("mongodb+srv://tejaskadam209_db_user:Tjtk2004@cluster0.1jsimeq.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
    logging.info("Mongo db collections connected")  

except Exception as e:
    logging.info("Mongo db cant be connected")
    raise CustomException(e, sys)



class UserRequest(BaseModel):
    user_id: str



db = client["spendwise"]
collection = db["expenses"]



    

@app.post("/getExpenses")
def getExpenses(request: UserRequest):
    logging.info("Post request recieved")
    try:

        user_obj_id = ObjectId(request.user_id) 
        logging.info("valid user id")
        

        ingested_df = pd.DataFrame({
            
        })
        for doc in collection.find({"user_id": user_obj_id}):
            spends.append(doc['amount'])
        return {"user_id": request.user_id, "expenses": spends}

    except Exception as e:
        raise CustomException(e,sys)
    

        











