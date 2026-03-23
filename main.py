from fastapi import FastAPI

app = FastAPI()

metal_prices = {
    "gold": 6200,
    "silver": 75,
    "platinum": 2500,
    "copper": 800
}

@app.get("/")
def home():
    return {"message": "Welcome to Metal Pricing API"}

@app.get("/price/{metal}")
def get_price(metal: str):
    metal = metal.lower()

    if metal in metal_prices:
        return {
            "metal": metal,
            "price": metal_prices[metal],
            "unit": "per gram",
            "currency": "INR"
        }
    else:
        return {
            "error": f"{metal} not available",
            "available_metals": list(metal_prices.keys())
        }