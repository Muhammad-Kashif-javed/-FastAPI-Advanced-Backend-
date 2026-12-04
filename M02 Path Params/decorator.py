#A decorator is a function that takes another function as an argument, 
#adds extra functionality to it, 
#and returns a new function without modifying the original function's code.
def decorator(func):
    def wrapper():
        print('Transaction Initiated')
        func()
        print('Transaction Completed')

    return wrapper


def hello():
    print('....Executing all steps of Transaction....')


hello1 = decorator(hello)

hello1()

#we can also direct call to decoratoe bt using symbol @
def decorator(func):
    def wrapper():
        print('Transaction Initiated')
        func()
        print('Transaction Completed')

    return wrapper

@decorator
def hello():
    print('....Executing all steps of Transaction....')


hello1()

#another example
def fence(f):
    def wrapper():
        print("+" * 10)
        f()
        print("+" * 10)
    return wrapper


@fence
def log():
    print("Kshif Javed")


log()
#--------------------------------------------------------
 # Normal Decorator VS  Decorator with Custom Parameter
#--------------------------------------------------------
# 1. Normal Decorator
def fence(f):
    def wrapper():
        print("+" * 10)
        f()
        print("+" * 10)

    return wrapper


@fence
def log():
    print("Asadullah AI")


log()

# 2– Decorator with Custom Parameter
def fence(symbol):

    def decorator(func):

        def wrapper():
            print(symbol * 10)
            func()
            print(symbol * 10)

        return wrapper

    return decorator


@fence("-")
def log():
    print("Asadullah AI")


log()
#A parameterized decorator is a decorator that accepts its own arguments (custom parameters) to control or customize the behavior of the decorated function.

#We can pass our own values to a decorator, such as "-", "*", or "#", to customize its behavior.



#-------------------------------------------------------------------------------------
#Decorators are very important in **FastAPI**
# because FastAPI uses decorators to connect Python functions with API endpoints (URLs).



## 1. Without FastAPI – Normal Python Function**
def get_student():
    return {"name": "Kashif", "age": 28}


print(get_student())
#2. With FastAPI – Using Decorator
from fastapi import FastAPI

app = FastAPI()


@app.get("/student")
def get_student():
    return {"name": "Kashif", "age": 28}

# @app.get("/student")
# @ means decorator syntax.
# app.get() registers a GET endpoint.
# "/student" is the API URL.
# get_student() is the function that runs when someone requests this endpoint.


#Your custom decorator:
'''without FASTAPI
@route("/shipment")
def get_shipment():
    return "Shipment information"'''
# with FASTAPI
@app.get("/shipment")
def get_shipment():
    return {"message": "Shipment information"}

"""
Both use a decorator.
Both accept a path.
Both associate a function with that path.
FastAPI additionally handles HTTP requests and responses."""\
#Each decorator registers a different API endpoint.



