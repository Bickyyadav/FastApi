from pydantic import BaseModel

class Blog(BaseModel):
    title: str
    description: str


# for the pydantic model  we call it as schema


class ShowBlog(BaseModel):
    title:str
    class config():
        orm_model=True

class user(BaseModel):
    name:str
    email:str
    password:str


class ShowUser(BaseModel):
    name:str
    email:str
    class config():
        orm_model=True


class Login(BaseModel):
    username:str
    password:str