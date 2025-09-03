from fastapi import FastAPI
from blog import models
from blog.database import engine
from blog.routers import blog, user, authentication

app = FastAPI(
    title="Blog API",
    description="A simple blog API built with FastAPI",
    version="1.0.0",
)





models.Base.metadata.create_all(bind=engine)

app.include_router(authentication.router)
app.include_router(blog.router)
app.include_router(user.router)



@app.get("/")
async def root():
    return {"message": "Hello World"}

