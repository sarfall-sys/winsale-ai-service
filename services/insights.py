
import pandas as pd

def generate_insights(sales_df, products_df):
    
    if sales_df.empty:
        return ["No sales data available."]
    
    if products_df.empty:
        return ["No product data available."]
    
    
    insights = []
    
    #Trends
    
    #Ensure sale_date is a string
    sales_df["sale_date"] = sales_df["sale_date"].astype(str)
    
    #Parse
    sales_df["sale_date"] = pd.to_datetime(sales_df["sale_date"], errors="coerce")
    ##Drop invalid dates
    sales_df = sales_df.dropna(subset=["sale_date"])


    grouped = sales_df.groupby(sales_df['sale_date'].dt.normalize()).sum()['quantity']
    
    if len(grouped) < 2:
        insights.append("Not enough data to determine trend")
    
    else:            
        if grouped.iloc[-1] > grouped.iloc[-2]:
            trend = "up"
        elif grouped.iloc[-1] < grouped.iloc[-2]:
            trend = "down"
        else:
            trend = "stable"
            
        insights.append(f"Overall sales trend is {trend}")
        
    # Low-sales insights and average sales analysis

    #Max and min 
    
    # Total quantity sold per product
    total_per_product = sales_df.groupby('product_id').sum()['quantity']
    
    # Identify products whose total sales are below the promotion threshold
    low_sales = total_per_product[total_per_product < 10]
    
    if not low_sales.empty:
        # Try to map product IDs to human-readable names if available
        promo_names = []
        if 'product_id' in products_df.columns:
            low_products_df = products_df[products_df['product_id'].isin(low_sales.index)]
            if 'product_name' in products_df.columns:
                promo_names = low_products_df['product_name'].astype(str).tolist()
            else:
                promo_names = low_products_df['product_id'].astype(str).tolist()
        else:
            promo_names = low_sales.index.astype(str).tolist()
        
        if promo_names:
            insights.append(
                f"Consider promoting the following low-selling products: {', '.join(promo_names)}"
            )
                
                
        avr_q = total_per_product
        average_quantity = avr_q.mean()
    
        if average_quantity < 10 and low_sales.empty:
    
            if average_quantity < 10:
            
                insights.append("Product sales might need promotion")
         
    
    return insights