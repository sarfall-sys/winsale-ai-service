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
    try:
        data = request.json
        if not data:
            return jsonify({"error": "No data provided"}), 400
        logger.info(f"Forecast request received with data: {data}")
        
        sales_data = pd.DataFrame(data.get("sales", []))
        
        result = get_forecast(sales_data)
        
        logger.info(f"Forecast result: {result}")
        return jsonify({"forecast": result})
    except Exception as e:
        logger.error(f"Error in forecast: {str(e)}")
        return jsonify({"error": str(e)}), 500
    
@app.route("/insights", methods=["POST"])
def insights():
    try:
        data = request.json
        if not data:
            return jsonify({"error": "No data provided"}), 400
        logger.info(f"Insights request received with data: {data}")
        sales = data.get("sales", [])
        products = data.get("products", [])
        
        sales_data = pd.DataFrame(sales)
        products_data = pd.DataFrame(products)

        if sales_data.empty or products_data.empty:
            return jsonify({"error": "Sales or products data is empty"}), 400
        
        result = generate_insights(sales_data, products_data)
        logger.info(f"Insights result: {result}")
        return jsonify({"insights": result})
    except Exception as e:
        logger.error(f"Error in insights: {str(e)}")
        return jsonify({"error": str(e)}), 500

@app.route("/anomalies", methods=["POST"])
def anomalies():
    try:
        data = request.json
        if not data:
            return jsonify({"error": "No data provided"}), 400
        logger.info(f"Anomalies request received with data: {data}")
        
        sales = data.get("sales", [])
        sales_data = pd.DataFrame(sales)
        result = detect_anomalies(sales_data)
        logger.info(f"Anomalies result: {result}")
        return jsonify({"anomalies": result})
    except Exception as e:
        logger.error(f"Error in anomalies: {str(e)}")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)