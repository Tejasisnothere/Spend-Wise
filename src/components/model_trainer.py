from src.logger import logging
from src.exception import CustomException
from prophet import Prophet
import pandas as pd
import sys
import os

class Extrapolate:
    def __init__(self, df_path, target_col, step):
        self.df_path = df_path
        self.df = None
        self.target = target_col
        self.step = step
        self.prop = Prophet()


    def read_df(self):
        try:
            self.df = pd.read_csv(self.df_path)
            logging.info("Read dataframe ")

            self.df.rename(columns={
                f"{self.targt}":"y"
            },inplace=True)

            


        except Exception as e:
            raise CustomException(e,sys)
        
    
    def predict(self):

        self.prop.fit(self.df)

        

