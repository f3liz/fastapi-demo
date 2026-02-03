# import FastAPI class from the library
from fastapi import FastAPI

# this creates FastAPI instance
app = FastAPI()

# similar to app.use("/")
@app.get("/")
def home():
    return {"message": "Hello, World!"}

# this would be a route
@app.get("/task/{task_id}")
def read_task(task_id: int):
    return {"task_id": task_id, "task": "Task number {}".format(task_id)}