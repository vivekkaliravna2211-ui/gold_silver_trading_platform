import requests
import time

# Cache storage
cache = {
    "gold": None,
    "silver": None,
    "time": 0
}

CACHE_TTL = 60  # seconds

def get_gold_silver_price():
    current_time = time.time()

    # ✅ Return cached data
    if current_time - cache["time"] < CACHE_TTL:
        return {
            "gold_price": cache["gold"],
            "silver_price": cache["silver"],
            "source": "cache"
        }

    # ❌ Fetch from API
    try:
        url = "https://api.metalpriceapi.com/v1/latest?api_key=89fc433e031b55e25a0c05d670ba978f&base=USD&currencies=XAU,XAG"
        response = requests.get(url)
        data = response.json()

        print(data)

        gold = 1/data["rates"]["XAU"]
        silver = 1/data["rates"]["XAG"]

        usd_to_inr = 83

       #usd to inr
        gold_inr = gold * usd_to_inr
        silver_inr = silver * usd_to_inr

       # ounce to gram
        gold_per_gram = gold_inr / 28.3495
        silver_per_gram = silver_inr / 28.3495

        # for 10 g use this 
        gold_10g = gold_per_gram * 10
        silver_10g = silver_per_gram * 10

        # Update cache
        cache["gold"] = gold
        cache["silver"] = silver
        cache["time"] = current_time

        return {
            "gold_1g":round(gold_per_gram, 2),
            "gold_10g":round(gold_10g, 2),
            "silver_1g":round(silver_per_gram, 2),
            "silver_10g":round(silver_10g, 2),
            "source":"live"
        }

    except Exception as e:
        return {"error": str(e)}