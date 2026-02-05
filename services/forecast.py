from flask import Flask, jsonify, request
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression


def get_forecast(sales_df):
    # Use sales data to generate forecast
    if sales_df.empty:
        return []
    
    forecast = []
    
    #Ensure sale_date is a string
    sales_df["sale_date"] = sales_df["sale_date"].astype(str)
    
    #Parse
    sales_df["sale_date"] = pd.to_datetime(sales_df["sale_date"], errors="coerce")
    ##Drop invalid dates
    sales_df = sales_df.dropna(subset=["sale_date"])

    # Aggregate daily quantities
    
    daily = sales_df.groupby(sales_df["sale_date"].dt.normalize())["quantity"].sum().reset_index()
    daily["day"] = np.arange(len(daily))
    
    #Train model
    
    model = LinearRegression()
    
    model.fit(daily[["day"]], daily["quantity"])
    
    # Predict the next 7 days
    next_days = np.array([[len(daily) + i] for i in range(7)])
    forecast_values = model.predict(next_days)
    
    # Use the actual indices used for prediction as the day values
    for day_index, q in zip(next_days.flatten(), forecast_values):
        forecast.append({"day": int(day_index), "predicted_qty": float(q)})
    
    return forecast