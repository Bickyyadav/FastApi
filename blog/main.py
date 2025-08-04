from fastapi import FastAPI,Depends,status,Response,HTTPException
from . import schemas, model,hashing
from .database import engine ,SessionLocal
# from passlib.context import CryptContext
from sqlalchemy.orm import Session

app= FastAPI()
# migration table in db
model.Base.metadata.create_all(engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/blog")
def create(request: schemas.Blog,db:Session=Depends(get_db)):
    new_blog = model.Blog(title=request.title,body=request.body)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog


# @app.get("/blog")
# def all(db:Session=Depends(get_db)):
#     blogs = db.query(model.Blog).all()
#     return blogs

@app.get("/blog/{id}",status_code=status.HTTP_201_CREATED,response_model=schemas.ShowBlog)
def all(id,response:Response,db:Session=Depends(get_db)):
    blogs = db.query(model.Blog).filter(model.Blog.id == id).first()
    if not blogs:
        return HTTPException(status_code=status.HTTP_404_NOT_FOUND)
        # response.status_code=status.HTTP_404_NOT_FOUND
        # return {'details':"Blog with the id {id} is not available"}
    return blogs



@app.delete("/blog/{id}",status_code=status.HTTP_204_NO_CONTENT)
def destroy(id,db:Session=Depends(get_db)):
    blog=db.query(model.Blog).filter(model.Blog.id==id).delete(synchronize_session=False)
    db.commit()
    return "done"


# update blog
@app.put("/blog/{id}",status_code=status.HTTP_202_ACCEPTED)
def update(id,request:schemas.Blog,db:Session=Depends(get_db)):
    # db.query(model.Blog).filter(model.Blog.id==id).update({"title":"updated Title"})
   blog= db.query(model.Blog).filter(model.Blog.id==id)
   if not blog.first():
        raise HTTPException(status.HTTP_404_NOT_FOUND,details=f"Blog with id {id} not found")
   blog.update(request)
   db.commit()
   return "updated"



# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto") 

@app.post("/user")
def create_user(request:schemas.user,db:Session=Depends(get_db)):
    # hashedPassword = pwd_context.hash(request.password)
    new_user=model.User(name=request.name,email=request.email, password=hashing.Hash.bcrypt(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# we want to get the user and we donot want to get the user 

@app.post("/user",response_model=schemas.ShowUser)
def create_user(request:schemas.user,db:Session=Depends(get_db)):
    # hashedPassword = pwd_context.hash(request.password)
    new_user=model.User(name=request.name,email=request.email, password=hashing.Hash.bcrypt(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user 


@app.get("/user/{id}",response_model=schemas.ShowUser)
def get_user(id:int,db:Session=Depends(get_db)):
    user = db.query(model.User).filter(model.User.id == id).first()
    if not user:
        raise HTTPException(status.HTTP_404_NOT_FOUND,details=f"Blog with id {id} not found")
    return user 
