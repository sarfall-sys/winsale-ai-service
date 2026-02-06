
import pandas as pd

def generate_insights(sales_df, products_df):
    
    if sales_df.empty:
        return ["No sales data available."]
    
    if products_df.empty:
        return ["No product data available."]
    
    
    insights = []

    #Normalize 
    sales_df["sale_date"] = pd.to_datetime(sales_df["sale_date"], errors="coerce")
    sales_df = sales_df.dropna(subset=["sale_date"]).sort_values("sale_date")


    #Trend ,last two days
    grouped = sales_df.groupby(sales_df["sale_date"].dt.normalize())["quantity"].sum()

    if len(grouped) >= 2:
            if grouped.iloc[-1] > grouped.iloc[-2]:
                trend = "up"
            elif grouped.iloc[-1] < grouped.iloc[-2]:
                trend = "down"
            else:
                trend = "stable"

            insights.append(f"Overall sales trend is {trend}")
    else:
            insights.append("Not enough data to determine trend")
            
    # Total per product
    total_sales = (
    sales_df.groupby("product_id")["quantity"]
    .sum()
    .sort_values(ascending=False)
    )

    # Remap product IDs to names if possible
    name_map = (
        products_df.set_index("id")["name"].to_dict()
        if "id" in products_df.columns and "name" in products_df.columns
        else {}
    )

        
    #Best selling product
    if len(total_sales) > 0:
        best_id = total_sales.idxmax()
        best_name = name_map.get(best_id, f"Product {best_id}")
        best_qty = int(total_sales.max())
        
        insights.append(f"Best-selling product: {best_name} ({best_qty} units).")

    # Worst selling product

    if len(total_sales) > 1:
        worst_id = total_sales.idxmin()
        worst_name = name_map.get(worst_id, f"Product {worst_id}")
        worst_qty = int(total_sales.min())

        insights.append(f"Worst-selling product: {worst_name} ({worst_qty} units).")
        
    #Low selling products 
    low_selling = total_sales[total_sales < total_sales.mean()]
    if len(low_selling) > 0:
        low_ids = low_selling.index.tolist()
        low_names = [name_map.get(pid, f"Product {pid}") if name_map is not None else f"Product {pid}" for pid in low_ids]
        insights.append(f"Low-selling products: {', '.join(low_names)}.")
        
    
    #Seasonality (weekly pattern)
    sales_df["day_of_week"] = sales_df["sale_date"].dt.day_name()
    weekly = sales_df.groupby("day_of_week")["quantity"].mean()

    ordered_days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    weekly = weekly.reindex(ordered_days)

    if not weekly.dropna().empty:
        insights.append(f"Peak sales day of the week: {weekly.idxmax()}.")
    
    #Average quantity insight
    avg_qty = sales_df["quantity"].mean()
    if avg_qty < 10:
        insights.append(
            "Overall product sales are low. Consider evaluating pricing or marketing."
    )
    elif avg_qty > 100:
        insights.append(
            "Overall product sales are high. Ensure inventory levels are sufficient."
    )
    return insights