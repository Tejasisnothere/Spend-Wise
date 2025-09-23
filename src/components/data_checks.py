from src.logger import logging
from src.exception import CustomException
import pandas as pd
import numpy as np
from datetime import datetime
import os
import sys
import calendar 

class dataChecks:
    def __init__(self):
        self.transdf = None
        self.waldf =  None
        self.wishdf = None

        self.salary = None
        self.rent = None
        self.rentDue = None
        self.grocery = None
        self.salaryDue = None
        self.funds = None

        self.wishAmt = None
        self.wishDue = None

        self.today = None

        self.fundsAfterNDExp = None

    def setAttributes(self):
        self.salary = self.waldf['salary'][0]
        self.rent = self.waldf['rent'][0]
        self.grocery = self.waldf['grocery'][0]
        self.funds = self.waldf['funds'][0]


        
        self.rentDue =      datetime(self.waldf['rentDue'][0])
        self.salaryDue =    datetime(self.waldf['salaryDue'][0])
        self.wishDue =      datetime(self.wishdf['date'])

        self.wishAmt = self.wishdf['amt']

        self.today = datetime.now()


        self.fundsAfterNDExp = self.salary - self.grocery - self.rent
        if(self.fundsAfterNDExp<0):
            print("Invalid, as cashinflow amount is lesser than cashoutflow amount")


    def getDataFrames(self):
        try:

            self.transdf = pd.read_csv("../../data/raw/transactions.csv")
            self.waldf = pd.read_csv("../../data/raw/wallet.csv")
            self.wishdf = pd.read_csv("../../data/raw/wishlist.csv")

            

        except Exception as e:

            raise CustomException(e,sys)

            
        
    def calcDateDiff(self,dt):
        days = self.today.date() - dt.date()

        if days<0:return False
        else: return days
    
    def wishChecks(self):
        days = self.calcDateDiff(self,self.wishDue)
        if days==False:
            return False
        
        else:
            if(self.fundsAfterNDExp * days/30 < self.wishAmt):
                return False
            else:
                return True
            


    def rentChecks(self):
        days = self.calcDateDiff(self,self.rentDue)
        if days==False:
            return True
        else:
            if self.funds >= self.rent:
                return True
            else:
                if (self.salaryDue.date() - self.rentDue.date() < 0):
                    return True
                else: return False

            

    def groceryChecks(self):
        if self.grocery/30 > self.funds:
            return False
        else:
            return True
                

    def checks(self):
        self.getDataFrames()
        self.setAttributes()

        if not (self.rentChecks()):
            logging.info("Less funds to manage for rent")
            return False
        
        if not self.groceryChecks():
            logging.info("Less funds to manage grocery")
            return False

        
        if not self.wishChecks():

            logging.info("Less funds to realistically achieve financial goal")
            return False
    
    
 
        return True
    






