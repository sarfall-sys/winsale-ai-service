
def detect_anomalies(sales_df):
    """
    Detects anomalous patterns in sales quantities within a dataset.

    This function analyzes the ``quantity`` column of the provided sales
    DataFrame and flags several types of anomalies based on simple
    statistical thresholds.

    Parameters
    ----------
    sales_df : pandas.DataFrame
        A DataFrame containing at least a ``quantity`` column with
        numeric values representing sales quantities over time. If the
        DataFrame is empty, no analysis is performed and an empty list
        is returned.

    Returns
    -------
    list of dict
        A list of anomaly records. Each record is a dictionary that
        includes a ``type`` key and, for point anomalies, the index
        (``index``) and observed value (``value``):

        * ``"spike"``: A point where ``quantity`` is greater than
          ``mean + 2 * std`` of the entire series.
        * ``"drop"``: A point where ``quantity`` is less than
          ``mean - 2 * std`` of the entire series.
        * ``"dead_stock"``: Triggered when the sum of the last 10
          ``quantity`` values is exactly zero, indicating no recent
          sales activity.
        * ``"fast_selling"``: A warning triggered when the sum of the
          last 3 ``quantity`` values exceeds ``mean + 2 * std``,
          indicating unusually rapid recent sales.
    """
    if sales_df.empty:
        return []
    
    anomalies = []
    #Standard deviation
    mean = sales_df["quantity"].mean()
    std = sales_df["quantity"].std()
    
    #Detect unusual drop or rise
    
    for idx, value in enumerate(sales_df["quantity"]):
        if value > mean + 2 * std:
            anomalies.append({"index": idx, "value": value, "type": "spike"})

        elif value < mean - 2 * std:
            anomalies.append({"index": idx, "value": value, "type": "drop"})
            
    #Identify dead stock
    
    if sales_df['quantity'].tail(10).sum() == 0:
        anomalies.append({"type": "dead_stock"})

    #Fast selling warning 
    if sales_df["quantity"].tail(3).mean() > mean + 2 * std:
        anomalies.append({"type": "fast_selling"})

    return anomalies