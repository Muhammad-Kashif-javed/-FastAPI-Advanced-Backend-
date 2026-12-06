# now we are return hardcoding data but in ideal case we have database
#we creat dict store some samples
# define dictionary and ssend data from dictionary as a response

from fastapi import FastAPI, HTTPException, status
from typing import Any

app = FastAPI()

shipment={
    1: {"weight": 1.2, "content": "Wooden Table", "status": "Shipped"},
    2: {"weight": 0.8, "content": "Desk Lamp", "status": "In Transit"},
    3: {"weight": 3.5, "content": "Office Chair", "status": "Processing"},
    4: {"weight": 0.4, "content": "Ceramic Mug Set", "status": "Delivered"},
    5: {"weight": 5.2, "content": "Bookshelf", "status": "Shipped"},
    6: {"weight": 1.7, "content": "Floor Lamp", "status": "In Transit"},
}


@app.get("/shipment/latest")  
def get_shippent_latest()->dict[str, Any]:   
    id = max(shipment.keys())                        #add data from dictionary and  take maximum  updated shipment
    return shipment[id]

@app.get("/shipment/{id}")  
def get_shippent(id:int)->dict[str, Any]: 
    if id not in shipment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Invalid id provided"
    )                                 # we not return we raise
    return shipment[id]
#if we check 7 no id we have no id we will face internal server error
# we need to show clear error so we use  HTTP exception to return error and we send status code 404 data not found 