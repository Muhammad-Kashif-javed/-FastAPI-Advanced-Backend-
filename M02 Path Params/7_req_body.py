
# req body send us in JSON form, client send dat in form of JSON, we get in dictionary form
#not in query parameters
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


@app.get("/product")
def get_product(id: int) -> dict[str, Any]:
    if id not in products:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product with the given ID was not found!",
        )
    return products[id]


@app.post("/product")
def create_product(data: dict[str, Any]) -> dict[str, int]:
    name = data["name"]          # KeyError (500!) if the client forgot "name"
    price = data["price"]        #here we send data as a request body to server
    stock = data["stock"]

    if price <= 0:
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE,
            detail="Product price must be greater than zero.",
        )

    # Validate stock quantity
    if stock < 0:
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE,
            detail="Stock cannot be negative.",
        )

    # New id = biggest existing id + 1
    new_id = max(products.keys()) + 1
    products[new_id] = {"name": name, "price": price, "stock": stock}

    # Return the new id so the client can fetch the product later
    return {"id": new_id}
#draw back in this no validation we do manually validation and miss key give us error
#difficult way to send req body like this----- solution of this is pydantic model
#so in post method we send data using query method or body(JSON)or both
#_______________________________________________
#we can also use query parameter

products2 = {
    3001: {"name": "iPhone 15", "price": 150000, "stock": 22},
    3002: {"name": "Samsung Galaxy S24", "price": 180000, "stock": 15},
    3003: {"name": "MacBook Pro", "price": 450000, "stock": 10},
    3004: {"name": "Dell Laptop", "price": 250000, "stock": 12},
    3005: {"name": "iPad Air", "price": 175000, "stock": 20},
    3006: {"name": "AirPods Pro", "price": 65000, "stock": 30},
    3007: {"name": "Apple Watch", "price": 95000, "stock": 18},
    3008: {"name": "Google Pixel 9", "price": 200000, "stock": 14},
    3009: {"name": "Sony Headphones", "price": 45000, "stock": 25},
    3010: {"name": "Logitech Keyboard", "price": 12000, "stock": 40},
}

@app.post("/product2")
def create_product(name:str, data: dict[str, Any]) -> dict[str, int]:
            # name will store in query parameter
    price = data["price"]        #These two will be consider in request body,    
    stock = data["stock"]   #so we use query para and body together, if any aurgument we do dict typehint that become request body 
                            # so dict type hint become req body and if single data type then FASTAPI consider it query parameter
    if price <= 0:
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE,
            detail="Product price must be greater than zero.",
        )

    # Validate stock quantity
    if stock < 0:
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE,
            detail="Stock cannot be negative.",
        )

    # New id = biggest existing id + 1
    new_id = max(products2.keys()) + 1
    products2[new_id] = {"name": name, "price": price, "stock": stock}

    # Return the new id so the client can fetch the product later
    return {"id": new_id}

# so client send data req body in JSON and server send data in request respponse body  JSON