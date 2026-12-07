# When you declare other function parameters 
# that are not part of the path parameters, they are automatically interpreted as "query" parameters.
# The query is the set of key-value pairs that go after the ? in a URL, separated by & characters.

from typing import Any

from fastapi import FastAPI,HTTPException, status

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

@app.get("/product")  #In the cas of path parameter we get id as parameter from client we use it in function
def get_poduct(id:int, name:str) -> dict[str,Any]: # we use id and name as  a query parameters
    if id not in products:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Invalid id provided"
        )                                 # we not return we raise
    return products[id]      # http://127.0.0.1:8000/product?id=1001
                             #http://127.0.0.1:8000/product?id=1002&name=Mechanical%20Keyboard
                              #d and name are query parameters
                              
#___________________________________________________________
# we also  make query parameters optional

products = {
    2001: {"name": "Gaming Mouse", "price": 24.99, "stock": 50},
    2002: {"name": "Wireless Keyboard", "price": 49.99, "stock": 22},
    2003: {"name": "Bluetooth Headphones", "price": 79.99, "stock": 15},
    2004: {"name": "Laptop Backpack", "price": 34.99, "stock": 28},
    2005: {"name": "Monitor", "price": 149.99, "stock": 8},
    2006: {"name": "USB Flash Drive", "price": 12.99, "stock": 60},
    2007: {"name": "Power Bank", "price": 39.99, "stock": 32},
}
 # IF USER NOT PROVIDE WE RETURN LATEST DATA
@app.get("/product2") 

def get_poduct(id:int| None=None) -> dict[str,Any]: 
    if not id:
        id=max(products.keys())       # case of no id user see max update(last) product 
        return products[id]
    #CHECK REQUESTED PRODUCT EXIST
    if id not in products:        # in the case of fake id 
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product with given id is not found"
        )                                 
    return products[id]    

# so path parameter we define in route path and query parameter we provide in functtion
#________________________________________________________________
 
                       