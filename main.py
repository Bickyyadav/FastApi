from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

# instance app
app =FastAPI()


# @app is the path operation decorator and get is the operation and /is the path 
@app.get("/")
def index():
    return "hey"


@app.get("/about")
def about():
    return {'data':{"name":"bicky"}}

# dynamic routing
@app.get("/blog/{id}")
def show(id: int):
    return {"data":id}


@app.get("/blog/{id}/comments")
def comments(id):
    return {"data":{"1","2"}} 


@app.get("/blog")
def index(limit,published:bool):
    if published:
        return {"data":f"{limit}blogs from the db"}
    else:
        return {"data":f"{limit}blogs from the db published blocks"}


class Blog(BaseModel):
    title: str
    body: str
    # published_at: Optional[bool]



@app.post("/blog")
def index(request:Blog):
    return {"data":f"Blog is created with request {request.title}"}


if __name__ == "__main___":
    uvicorn.run(app,host="127.0.0.1",port=9000)
