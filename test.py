from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

app = FastAPI()


class Blog(BaseModel):
    title: str
    body : str
    published: Optional[bool]


@app.get("/blog")
async def index(limit=10, published: bool= True, sort: Optional[str]=None):
    if published == True:
        return {'data':f'{limit} published blogs from list'}
    else:
        return {'data':f'{limit} blogs from list'}
    


@app.get("/blog/unpublished")
async def unpublished():
    return {"data": "All unpublished blogs"}

@app.get("/blog/{id}")
async def get_a_blog(id:int) -> dict:
    return {"data": id}



@app.get("/blog/{id}/comments")
async def get_blog_comments(id:int):
    return {'data': {"1":"20"}}


@app.post("/blog")
async def create_blog(blog: Blog):
    return blog
    return {"data": "blog has been created"}
