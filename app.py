from flask import Flask, jsonify, request

from services.forecast import get_forecast
from services.insights import generate_insights
from services.anomalies import detect_anomalies 
import logging
import pandas as pd

app = Flask(__name__)
logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

@app.route("/ai" ,methods=["GET"])

def home():
    return jsonify({"status": "AI service running"})

@app.route("/forecast", methods=["POST"])
def forecast():
    data = request.get_json()

    sales = data.get("sales_data", [])

    if not sales:
        return {"error": "No sales data found in request."}, 400

    sales_df = pd.DataFrame(sales)

    forecast = get_forecast(sales_df)
    return {"forecast": forecast}
        
@app.route("/insights", methods=["POST"])
def insights():
    data = request.get_json()
    
    logger.info(f"Received insights request data: {data}")
    
    sales = data.get("sales_data", [])
    products = data.get("products", [])
    
    sales_df = pd.DataFrame(sales)
    products_df = pd.DataFrame(products)
    
    insights = generate_insights(sales_df, products_df)
    
    return jsonify({"insights": insights})


@app.route("/anomalies", methods=["POST"])
def anomalies():
    data = request.get_json()

    sales = data.get("sales_data", [])

    if not sales:
        return {"error": "No sales data found in request."}, 400

    sales_df = pd.DataFrame(sales)

    result = detect_anomalies(sales_df)
    logger.info(f"Anomalies result: {result}")

    return jsonify({"anomalies": result})


if __name__ == "__main__":
    app.run(debug=True)