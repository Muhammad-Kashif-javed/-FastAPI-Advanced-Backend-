from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}

# Your first FastAPI app
# Run:  fastapi dev path
# In my case
# Run:fastapi dev M01-introduction/first_api.py