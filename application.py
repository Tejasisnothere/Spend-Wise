from pymongo import MongoClient
from bson.objectid import ObjectId
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from src.logger import logging
from src.exception import CustomException
import sys
import pandas as pd
import os
from src.components.data_checks import dataChecks
from 

logging.info("App started")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))
DATA_DIR = os.path.join(BASE_DIR, "data", "raw")
os.makedirs(DATA_DIR, exist_ok=True)


application = FastAPI()

app = application

try:

    client = MongoClient("mongodb+srv://tanishqbhanotwrk:Tanishq.2005@cluster0.qzsxqfh.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0")
    logging.info("Mongo db collections connected")  

except Exception as e:
    logging.info("Mongo db cant be connected")
    raise CustomException(e, sys)



class UserRequest(BaseModel):
    user_id: str



db = client["test"]



wallet = db["wallets"]

transactions = db["transactions"]
wishlist = db["wishlists"]
user = db['users']

def dataIngestion(request):
    print("helo")
    for doc in wallet.find({"createdBy": request.user_id}):
        print(doc)

    for doc in transactions.find({"createdBy": request.user_id}):
        print(doc)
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

        print("datasets")
        wallet_csv = os.path.join(DATA_DIR, "wallet.csv")
        transactions_csv = os.path.join(DATA_DIR, "transactions.csv")
        wishlist_csv = os.path.join(DATA_DIR, "wishlist.csv")
        print("Created")
        logging.info("raw dataset paths valid")


        for doc in wallet.find({"createdBy": user_obj_id}):
            newrow = pd.DataFrame([
                {
                    "salary":doc['Salary'],
                    "salaryDue":doc['SalaryDueOn'],
                    "rentDue":doc['rentDueOn'],
                    "grocery":doc['Grocery'],
                    "funds":doc['amount'],
                    "rent":doc['rent']
                }
            ])

            wallet_df = pd.concat([wallet_df, newrow],ignore_index=True)
        
        wallet_df.to_csv(wallet_csv)

        logging.info("raw wallet df saved")


        for doc in transactions.find({"createdBy": user_obj_id}):
            newrow = pd.DataFrame([
                {
                    "name":doc["name"],
                    "amt":doc["amount"],
                    "category":doc["category"],
                    "status":doc["paymentStatus"],
                    "dueDate":doc["dueDate"]
                }
            ])
            trans_df = pd.concat([trans_df, newrow],ignore_index=True)

        
        trans_df['amt'] = -trans_df['amt']
        trans_df.to_csv(transactions_csv)

        logging.info("raw transactions df saved")


        for doc in wishlist.find({"createdBy": user_obj_id}):
            newrow = pd.DataFrame([
                {
                    "name":doc["name"],
                    "date":doc["goalDate"],
                    "amt":doc["price"],

                }
            ])
            wish_df = pd.concat([wish_df, newrow], ignore_index=True)
        
        wish_df.to_csv(wishlist_csv)

        logging.info("raw wish df saved")
        

    except Exception as e:
        raise CustomException(e,sys)
    




def dataIngestionDirect(user_id):
    print("helo")
    for doc in wallet.find({"createdBy": user_id}):
        print(doc)

    for doc in transactions.find({"createdBy": user_id}):
        print(doc)
    logging.info("Post request recieved")
    try:

        user_obj_id = ObjectId(user_id) 
        logging.info("valid user id")
        
        wish_df = pd.DataFrame({
            "name":[],
            "date":[],
            "amt":[],
        })

        trans_df = pd.DataFrame({
            "name":[],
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

        print("datasets")
        wallet_csv = os.path.join(DATA_DIR, "wallet.csv")
        transactions_csv = os.path.join(DATA_DIR, "transactions.csv")
        wishlist_csv = os.path.join(DATA_DIR, "wishlist.csv")
        print("Created")
        logging.info("raw dataset paths valid")


        for doc in wallet.find({"createdBy": user_obj_id}):
            newrow = pd.DataFrame([
                {
                    "salary":doc['Salary'],
                    "salaryDue":doc['SalaryDueOn'],
                    "rentDue":doc['rentDueOn'],
                    "grocery":doc['Grocery'],
                    "funds":doc['amount'],
                    "rent":doc['rent']
                }
            ])

            wallet_df = pd.concat([wallet_df, newrow],ignore_index=True)
        
        wallet_df.to_csv(wallet_csv)

        logging.info("raw wallet df saved")


        for doc in transactions.find({"createdBy": user_obj_id}):
            newrow = pd.DataFrame([
                {
                    "name":doc["name"],
                    "amt":doc["amount"],
                    "category":doc["category"],
                    "status":doc["paymentStatus"],
                    "dueDate":doc["dueDate"]
                }
            ])
            trans_df = pd.concat([trans_df, newrow],ignore_index=True)

        
        trans_df['amt'] = -trans_df['amt']
        trans_df.to_csv(transactions_csv)

        logging.info("raw transactions df saved")


        for doc in wishlist.find({"createdBy": user_obj_id}):
            newrow = pd.DataFrame([
                {
                    "name":doc["name"],
                    "date":doc["goalDate"],
                    "amt":doc["price"],

                }
            ])
            wish_df = pd.concat([wish_df, newrow], ignore_index=True)
        
        wish_df.to_csv(wishlist_csv)

        logging.info("raw wish df saved")
        

    except Exception as e:
        raise CustomException(e,sys)
    














    

@app.post("/getExpenses")
def getExpenses(request: UserRequest):
    try:

        dataIngestion(request=request)
        print('helo')
        return {"status": "success", "message": "Expenses ingested successfully"}
    except Exception as e:
        raise CustomException(e,sys)


@app.post("/predict")
def getPrediction(request: UserRequest):
    dataIngestion(request=request)

    dc = dataChecks()
    valid = dc.checks()

    if(valid):
        pass 
    else:
        logging.info("Some problem.")






@app.get("/graph/{user_id}")
def getGraph(request:Request, user_id: str):
    
    for doc in wallet.find({"createdBy": user_id}):
        print(doc)

    for doc in transactions.find({"createdBy": user_id}):
        print(doc)
    logging.info("Post request recieved")
    try:

        user_obj_id = ObjectId(user_id) 
        logging.info("valid user id")
        
        wish_df = pd.DataFrame({
            "name":[],
            "date":[],
            "amt":[],
        })

        trans_df = pd.DataFrame({
            "name":[],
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

        print("datasets")
        wallet_csv = os.path.join(DATA_DIR, "wallet.csv")
        transactions_csv = os.path.join(DATA_DIR, "transactions.csv")
        wishlist_csv = os.path.join(DATA_DIR, "wishlist.csv")
        print("Created")
        logging.info("raw dataset paths valid")


        for doc in wallet.find({"createdBy": user_obj_id}):
            newrow = pd.DataFrame([
                {
                    "salary":doc['Salary'],
                    "salaryDue":doc['SalaryDueOn'],
                    "rentDue":doc['rentDueOn'],
                    "grocery":doc['Grocery'],
                    "funds":doc['amount'],
                    "rent":doc['rent']
                }
            ])

            wallet_df = pd.concat([wallet_df, newrow],ignore_index=True)
        
        wallet_df.to_csv(wallet_csv)

        logging.info("raw wallet df saved")


        for doc in transactions.find({"createdBy": user_obj_id}):
            newrow = pd.DataFrame([
                {
                    "name":doc["name"],
                    "amt":doc["amount"],
                    "category":doc["category"],
                    "status":doc["paymentStatus"],
                    "dueDate":doc["dueDate"]
                }
            ])
            trans_df = pd.concat([trans_df, newrow],ignore_index=True)

        
        trans_df['amt'] = -trans_df['amt']
        trans_df.to_csv(transactions_csv)

        logging.info("raw transactions df saved")


        for doc in wishlist.find({"createdBy": user_obj_id}):
            newrow = pd.DataFrame([
                {
                    "name":doc["name"],
                    "date":doc["goalDate"],
                    "amt":doc["price"],

                }
            ])
            wish_df = pd.concat([wish_df, newrow], ignore_index=True)
        
        wish_df.to_csv(wishlist_csv)

        logging.info("raw wish df saved")
        
        return templates.TemplateResponse("dashboard.html", {"request": request, "user_id": user_id})

    except Exception as e:
        raise CustomException(e,sys)
    

    
        










# def get_user_expenses_from_db(user_id: str):
#     # In a real app, this would query MongoDB or another DB
#     df = pd.read_csv("./data/raw/transactions.csv")
#     jsoned_df = df.to_json(orient='records')

#     return jsoned_df


# @app.get("/api/expenses/{user_id}")
# def get_expenses_data(user_id: str):
#     """This endpoint's only job is to return expense data as JSON."""
#     expenses = get_user_expenses_from_db(user_id)
#     return expenses