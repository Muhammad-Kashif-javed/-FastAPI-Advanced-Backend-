#We have an online store with different products.
#Path Parameter: Tells us what information we want.
#Query Parameter: Tells us which product we want.
# Path parameter + query parameter together
from typing import Any

from fastapi import FastAPI, HTTPException, status

app = FastAPI()

products = {
    1001: {"name": "Wireless Mouse", "price": 18.99, "stock": 42},
    1002: {"name": "Mechanical Keyboard", "price": 64.99, "stock": 18},
    1003: {"name": "USB-C Hub", "price": 29.99, "stock": 35},
    1004: {"name": "Laptop Stand", "price": 39.99, "stock": 12},
    1005: {"name": "Webcam", "price": 54.99, "stock": 25},
}


#   {field} -> path parameter      id -> query parameter
#It can be: name, price ,stock
#or example: /product/name ---- Here, name is the path parameter value.

@app.get("/product/{field}")
def get_product_field(field: str, id: int) -> dict[str, Any]:
    if id not in products:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Product not found")  #http://127.0.0.1:8000/product/name?id=9999 # {"detail":"Product not found"}
    if field not in products[id]:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"Unknown field '{field}'")  #http://127.0.0.1:8000/product/color?id=1001  #{"detail":"Unknown field 'color'"}
    

    return {field: products[id][field]} 
# we return dictionary



#http://127.0.0.1:8000/product/price?id=1004
#http://127.0.0.1:8000/product/name?id=1004



# we use get method client req server and server return data 
#get use  for readibg existing data

