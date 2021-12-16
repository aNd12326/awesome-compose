from fastapi import FastAPI

import utils.transport
import utils.session
app = FastAPI()


@app.get("/")
def hello_world():
    return {"message": "OK"}
