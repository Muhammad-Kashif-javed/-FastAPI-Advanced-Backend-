

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/shipment")
def get_shippent():
    return {"content": "woodtable", "status":"shipped"}
# This route return all data which on server but we want one Product data for shipment we provide id
# like product id or student id. {porduct_id}  {student_id} is a Path Parameter. for specific data

@app.get("/shipment/{id}")  #id must be int so by using type hints we secopfy its data type 
def get_shippent(id:int)-> int|str: #(return tpye int or str)   # if user provide str as apath parameter in id FASTAPI validate
    return {"id": id,                                       # show eroor input should be integer
        "content": "woodtable", 
        "status":"shipped"}

@app.get("/shipment/{id}")  #if we add float actually we provide dictionary keyvalue(str), pair(int|str|float)
def get_shippent(id:int)->dict[str, int|str|float]:   
    return {"id": id,        
        "weight": 1.2,
        "content": "woodtable", 
        "status":"shipped"}

from typing import Any
@app.get("/shipment/{id}")  
def get_shippent(id:int)->dict[str, Any]:   # to avoid so mess we write Any and import it from typing
    return {"id": id,        
        "weight": 1.2,
        "content": "woodtable", 
        "status":"shipped"}

# we also consider ordering when we creat end points
