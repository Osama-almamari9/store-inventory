from fastapi import FastAPI, HTTPException 

app = FastAPI()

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
        raise HTTPException(status_code=400, detail="Quantity must be at least 1")
    if product_id not in products:
        raise HTTPException(status_code=404, detail="Product not found")

    product = products[product_id]

    if quantity > product["stock"]:
        raise HTTPException(status_code=409, detail="Not enough stock")

    product["stock"] = product["stock"] - quantity
    return {"message": "Purchase successful", "remaining": product["stock"]}