from flask import Flask, jsonify, request
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression


def get_forecast(sales_df):
    # Use sales data to generate forecast
    if sales_df.empty:
        return ["No sales data available."]
    
    # Work on a copy to avoid mutating the caller's DataFrame
    sales_df = sales_df.copy()
    
    #Normalize
    sales_df["sale_date"] = pd.to_datetime(sales_df["sale_date"], errors="coerce")
    sales_df = sales_df.dropna(subset=["sale_date"]).sort_values("sale_date")
    
    # Ensure numeric quantity
    sales_df["quantity"] = pd.to_numeric(sales_df["quantity"], errors="coerce").fillna(0)
    
    #Daily
    daily = (
        sales_df.groupby(sales_df["sale_date"].dt.normalize())["quantity"]
        .sum()
        .reset_index()
    )
    
    if len(daily) < 2:
        return ["Not enough data for forecasting."]
    
    # Add day index
    daily["day"] = np.arange(len(daily))
    
    print(daily)
    
    #Train model
    model = LinearRegression()
    model.fit(daily[["day"]], daily["quantity"])
    
    # Predict the next 7 days
    next_days = np.array([[len(daily) + i] for i in range(7)])
    forecast_values = model.predict(next_days)
    
    # Use the actual indices used for prediction as the day values
    forecast = [
        {"day": int(day_index), "predicted_qty": float(q)}
        for day_index, q in zip(next_days.flatten(), forecast_values)
    ]
    
    return forecast