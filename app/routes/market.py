from fastapi import APIRouter
from app.services.data_service import get_gold_silver_price

router = APIRouter(prefix="/market", tags=["Market"])

@router.get("/prices")
def prices():
    return get_gold_silver_price()

# from fastapi import APIRouter
# import requests
# from datetime import date, timedelta

# router = APIRouter()

# @router.get("/market/history")
# def get_history(range: str = "1d"):

#     today = date.today()

#     if range == "1d":
#         start = today - timedelta(days=1)
#     elif range == "7d":
#         start = today - timedelta(days=7)
#     elif range == "1m":
#         start = today - timedelta(days=30)
#     else:
#         start = today - timedelta(days=1)

#     url = "https://api.metalpriceapi.com/v1/timeframe"

#     params = {
#         "api_key": "89fc433e031b55e25a0c05d670ba978f",  
#         "start_date": str(start),
#         "end_date": str(today),
#         "base": "USD",
#         "currencies": "XAU,XAG"    
#     }

#     response = requests.get(url, params=params)
#     return response.json()