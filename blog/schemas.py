"""Schemas for blog application."""

from pydantic import BaseModel
from typing import Optional, List

class BlogBase(BaseModel):
    title: str
    body: str
    published: Optional[bool] = True

class Blog(BlogBase):
    pass

class ShowBlog(BlogBase):
    id: int
    
    class Config:
        from_attributes = True


class ShowUser(BaseModel):
    name: str
    email: str
    blogs: List[Blog] = []


    class Config:
        from_attributes=True 


class User(BaseModel):
    name: str
    email: str
    password: str



class Login(BaseModel):
    username: str
    password: str




class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None