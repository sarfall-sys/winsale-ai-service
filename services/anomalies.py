import pandas as pd

def detect_anomalies(df):
    if df.empty:
        return []

    df["sale_date"] = pd.to_datetime(df["sale_date"])
    df = df.sort_values("sale_date")

    anomalies = []

    # Use percentiles (works well for small data!)
    q10 = df["quantity"].quantile(0.10)
    q90 = df["quantity"].quantile(0.90)
    median_qty = df["quantity"].median()

    # Define thresholds relative to median (more stable for small datasets)
    spike_threshold = median_qty * 2.5
    drop_threshold = median_qty * 0.4

    # Detect point anomalies (spike / drop)
    for _, row in df.iterrows():
        q = row["quantity"]

        if q >= spike_threshold or q >= q90:
            anomalies.append({
                "type": "spike",
                "product_id": row["product_id"],
                "quantity": q,
                "sale_date": row["sale_date"].strftime("%Y-%m-%d"),
                "reason": "Unusually high compared to typical sales"
            })

        elif q <= drop_threshold or q <= q10:
            anomalies.append({
                "type": "drop",
                "product_id": row["product_id"],
                "quantity": q,
                "sale_date": row["sale_date"].strftime("%Y-%m-%d"),
                "reason": "Unusually low compared to typical sales"
            })

    # Detect dead stock (no sales for X days)
    df_last = df.groupby("product_id")["sale_date"].max().reset_index()
    now = df["sale_date"].max()

    for _, row in df_last.iterrows():
        days_since = (now - row["sale_date"]).days

        if days_since >= 20:  # small datasets → reduce threshold!
            anomalies.append({
                "type": "dead_stock",
                "product_id": row["product_id"],
                "days_without_sales": days_since,
                "reason": "No recent sales for the product"
            })

    # Detect fast selling (multiple sales very close in time)
    df["prev_date"] = df.groupby("product_id")["sale_date"].shift(1)
    df["gap"] = (df["sale_date"] - df["prev_date"]).dt.days

    fast = df[(df["gap"] >= 0) & (df["gap"] <= 2)]  # sold again within 2 days

    for _, row in fast.iterrows():
        anomalies.append({
            "type": "fast_selling",
            "product_id": row["product_id"],
            "quantity": row["quantity"],
            "sale_date": row["sale_date"].strftime("%Y-%m-%d"),
            "reason": "Sold again quickly within a short interval"
        })

    return anomalies
