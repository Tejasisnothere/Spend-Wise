import pandas as pd
from prophet import Prophet
import os
import sys
from src.logger import logging
from src.exception import CustomException


class ModelPipeline:
    def __init__(self, path, date_col, target_col, periods):
        self.model_path = path
        self.date_col = date_col
        self.target_col = target_col
        self.df = None
        self.periods = periods    
        self.prop_df = None
        self.proph = Prophet()
        self.future = None
        self.forecast = None

    def getData(self):
        self.df = pd.read_csv(self.model_path)
        self.prop_df = self.df[[self.date_col, self.target_col]].copy()
        self.prop_df.rename(
            columns={
                self.date_col: 'ds',
                self.target_col: 'y'
            }, inplace=True
        )
        self.prop_df['ds'] = pd.to_datetime(self.prop_df['ds'])
        self.prop_df['ds'] = self.prop_df['ds'].dt.normalize()

    def propSetup(self):
        self.proph.fit(self.prop_df)
        self.future = self.proph.make_future_dataframe(periods=self.periods)
        self.forecast = self.proph.predict(self.future)
        
    def prophPipeline(self):
        self.getData()
        self.propSetup()
        return self.forecast

    
    def get_future_predictions(self):
        
        if self.forecast is None:
            print("Pipeline has not been run. Please call prophPipeline() first.")
            return []
            
        
        future_forecasts = self.forecast.tail(self.periods)
        
        
        prediction_values = future_forecasts['yhat']
        
        return prediction_values.tolist()

    def plot_forecast(self):
        
        if self.forecast is not None:
            fig = self.proph.plot(self.forecast)
            fig.show()
        else:
            print("You must run the pipeline first to generate a forecast to plot.")

    


m = ModelPipeline("../../data/raw/transactions.csv", "dueDate", "amt", 10)

m.prophPipeline()

future_predictions_array = m.get_future_predictions()

print("\n--- Array of Future Predictions ---")
print(future_predictions_array)

print(f"\nType of result: {type(future_predictions_array)}")
print(f"Number of predictions: {len(future_predictions_array)}")