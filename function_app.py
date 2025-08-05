import azure.functions as func
import logging

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)

@app.route(route="sec_edgar_data_extract")
def sec_edgar_data_extract(req: func.HttpRequest) -> func.HttpResponse:
    import pandas as pd
    from io import StringIO

    logging.info('Financial CSV processing Azure Function triggered.')

    # Dummy CSV string (replace with SharePoint-pulled CSV later)
    dummy_csv = """category,amount
asset,100000
liability,40000
asset,75000
liability,30000
asset,25000
"""

    # Parse the CSV
    df = pd.read_csv(StringIO(dummy_csv))

    # Compute totals
    total_assets = df[df['category'] == 'asset']['amount'].sum()
    total_liabilities = df[df['category'] == 'liability']['amount'].sum()
    net_worth = total_assets - total_liabilities

    result = {
        "total_assets": total_assets,
        "total_liabilities": total_liabilities,
        "net_worth": net_worth
    }

    import json

    return func.HttpResponse(
    body=json.dumps({
        "message": "The total assets, liabilities and net worth are as follows:",
        "data": result
    }, default=str),
    mimetype="application/json",
    status_code=200
)

