
#  POST: create a product (data as query parameters)
from typing import Any

from fastapi import FastAPI, HTTPException, status

app = FastAPI()

products = {
    1001: {"name": "Wireless Mouse", "price": 18.99, "stock": 42},
    1002: {"name": "Mechanical Keyboard", "price": 64.99, "stock": 18},
    1003: {"name": "USB-C Hub", "price": 29.99, "stock": 35},
    1004: {"name": "Laptop Stand", "price": 39.99, "stock": 12},
    1005: {"name": "Webcam", "price": 54.99, "stock": 25},
    1006: {"name": "Bluetooth Speaker", "price": 44.99, "stock": 30},
    1007: {"name": "External SSD", "price": 89.99, "stock": 10},
}


@app.get("/product")                                   #http://127.0.0.1:8000/product?id=1002
def get_product(id: int) -> dict[str, Any]:
    if id not in products:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product with the given ID was not found!",
        )
    return products[id]

#post endpoint use to creat date
# Same URL as GET - different METHOD, so no clash
#We generally don't send POST requests directly from the browser's address bar 
# because the address bar sends a GET request.


@app.post("/product")
def create_product(name: str, price: float, stock: int) -> dict[str, int]:

    if price <= 0:                             #if price o then also data will save we write exception
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE,
            detail="Product price must be greater than zero.",
        )


    # Validate stock quantity
    if stock < 0:                                        #if stock o then also data will save we write exception
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE,
            detail="Stock cannot be negative.",
        )

    # New id = biggest existing id + 1
    new_id = max(products.keys()) + 1
    products[new_id] = {"name": name, "price": price, "stock": stock}

    # Return the new id so the client can fetch the product later
    return {"id": new_id}

# When you need to send data from a client (let's say, a browser) to your API, you send it as a request body.
#Sending a body with a GET request ,  get req is public, everyone can read URL, that'swhy we use post method.
# next concept
# from client we recived request body --- name , price , stock these are keys and have values.
#This send to  API in JSON (key values) form and receive to server
# we access above[def create_product(name: str, price: float, stock: int) -> dict[str, int]:]
#  as a query parameters. but problem is that if number of fields grows the URL becomes loaded 
#like [http://127.0.0.1:8000/product?name=iphone&price=150000&stock=25]
#client send data as request body in JSON form we get in query form its not fine
# we should responsew body send in json form and slso receive from client in json form not as a query parameters
#  so we change this ---- def create_product(name: str, price: float, stock: int) -> dict[str, int]:
# @app.post("/product")
# def create_product(data: dict[str,Any]) -> dict[str, int]: (so Request body data via post has to be get like this)
#------furture in next file
