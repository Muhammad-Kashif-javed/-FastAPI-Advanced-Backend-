# Now our in M0# folder CRUD  API is compeleted, we can creat, read, update , delete data
# we cannot validate data which we received or responsed because Any datatype meam we received or responsed any data value.
#we use Pydantic Model for data validation(In M03 folder we add manual validation (so we add a lot validation manually by using if else condtions or something)
# e.g if price <0: the expection rises)
# Why Pydantic?  dict body (no validation) vs BaseModel

from typing import Any

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

class Product(BaseModel):             # Product model----> validate data using paydantic
    name: str
    price : float
    stock:int
    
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
    
 

  
### CREATE
@app.post("/product")
def create_product(data:Product) -> Product:       #data: Product → Using Product model we validate  Incoming JSON .
                                       # Product → return function expected ---- that is type Product .
    name  = data.name
    price = data.price
    stock = data.stock   
                            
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

   
    new_id = max(products.keys()) + 1
    products[new_id] = {"name": name, 
                        "price": price, 
                        "stock": stock
                        }                     #Product saved in  dictionary

  
    return products[new_id]                # we return in dictionary but we are  receiving  incoming JSON in Pydantic Model (Product) 


'''
  Who Creates the JSON?
The client creates the JSON.

In our example, we are using Swagger UI as our client.

When we open the POST endpoint in Swagger and enter this data:
{
    "name": "Love Game",
    "price": 5666,
    "stock": 78
}


Swagger sends this data to the FastAPI server in JSON format.
'''
'''
Operation- Type
Receive- Pydantic Model
Store- Dictionary
Return- Dictionary
Client- receives	JSON
'''

'''
 Complete Process
1. Swagger creates and sends JSON.
2. FastAPI receives the HTTP POST request.
3. Pydantic validates the JSON data.
4. FastAPI converts JSON into a Python object.
5. We access values using dot notation, such as data.name.
6. We store the product in a Python dictionary.
7. We return the product as a response.
8. FastAPI serializes the response into JSON.
Remember:

Swagger → JSON → FastAPI → Pydantic Model → Python Dictionary → JSON Response'''