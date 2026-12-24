import json
import logging
import time
from fastapi import FastAPI, HTTPException
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI()
Instrumentator().instrument(app).expose(app)

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger("store")


def log(level, event, **data):
    record = {
        "time": time.strftime("%Y-%m-%d %H:%M:%S"),
        "level": logging.getLevelName(level),
        "student": "Osama Almamari",
        "event": event,
    }
    record.update(data)
    logger.log(level, json.dumps(record))

products = {
    1: {"name": "Laptop", "stock": 10},
    2: {"name": "Phone", "stock": 3},
    3: {"name": "Mouse", "stock": 2},
}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products")
def list_products():
    return products

@app.post("/buy")
def buy(product_id: int, quantity: int):
    if quantity < 1:
        log(logging.WARNING, "invalid_quantity", quantity=quantity)
        raise HTTPException(status_code=400, detail="Quantity must be at least 1")
    if product_id not in products:
        log(logging.WARNING, "product_not_found", product_id=product_id)
        raise HTTPException(status_code=404, detail="Product not found")

    product = products[product_id]

    if quantity > product["stock"]:
        log(logging.WARNING, "not_enough_stock", product=product["name"], quantity=quantity)
        raise HTTPException(status_code=409, detail="Not enough stock")

    product["stock"] = product["stock"] - quantity
    log(logging.INFO, "purchase_success", product=product["name"], quantity=quantity)
    if product["stock"] == 0:
        log(logging.ERROR, "out_of_stock", product=product["name"])
    return {"message": "Purchase successful", "remaining": product["stock"]}