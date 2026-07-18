from datetime import date
from pyexpat import model
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt

app=FastAPI()

@app.post("/predict-expense")
def predict_expense(data: dict):

    df=pd.DataFrame(data["historicalData"].items(),columns=['ds','y']) 
    df['ds']=pd.to_datetime(df['ds'])
    print("DataFrame created for prediction:", df)
    print("Received historical data for prediction:", data["historicalData"])
    # prediction logic here
    model=Prophet()
    model.fit(df)
    future=model.make_future_dataframe(periods=1,freq='ME')
    forecast=model.predict(future)
    print(forecast)
    nextMonthExpense=forecast['yhat'].iloc[-1]
    return {"nextMonthExpense": nextMonthExpense, "date": forecast['ds'].iloc[-1].strftime('%Y-%m-%d')}