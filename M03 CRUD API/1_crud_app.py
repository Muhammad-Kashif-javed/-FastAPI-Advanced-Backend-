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
### read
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
def create_product(name:str, data: dict[str, Any]) -> dict[str, int]:

    price = data["price"]           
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

   
    new_id = max(products.keys()) + 1
    products[new_id] = {"name": name, 
                        "price": price, 
                        "stock": stock
                        }

  
    return {"id": new_id}


#udate data we use put method we use same route our HTTP method are different
### UPDATE (replace everything) - every field is required

@app.put("/product")
def replace_product(id: int, name: str, price: float,stock: int) -> dict[str, Any]:

    if id not in products:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product with the given ID was not found!"
        )

    # Replace the complete product
    products[id] = {
        "name": name,
        "price": price,
        "stock": stock
    }

    return products[id]
# if we want tyo update one value  not every value then we use patch method
'''
@app.patch("/product")
def patch_product(id: int, name: str |None=None, 
                  price:float |None=None,
                  stock:int |None=None,
                  ) -> dict[str, Any]:
    product = products[id]
    if name is not None:
        product["name"] = name
    if price is not None:
        product["price"] = price
    if stock is not None:
        product["stock"] = stock
    products[id] = product
    return product
   '''
#actually this not efficient
"""
def patch_product(id: int, name: str |None=None, 
                  price:float |None=None,
                  stock:int |None=None,
                  ) -> dict[str, Any]:
                  """
                  #we use type hint  dict
                  
# above method of patch not efficient
### UPDATE (partial) - body holds only the fields to change
@app.patch("/product")
def update_product(id: int, body: dict[str, Any]) -> dict[str, Any]:  # only id is query parameter
  
    products[id].update(body)                 # only the given keys change
    return products[id]                #dict give us update method only chossen vlue will update
#if we want delete data
@app.delete("/product")
def delete_product(id: int) -> dict[str, str]:
     products.pop(id)
     return {"detail": f"Product with id #{id} is deleted!"}
 
 #our CRUD API is compeleted
 # Here is problem which data we are receving as  a req or sending as a response
 # we cannot validate it. because Any mean we receive any data type and send any data
 #there is no valodation so its solution is pydantic Model.