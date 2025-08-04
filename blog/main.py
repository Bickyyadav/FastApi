from fastapi import FastAPI,Depends,status,Response,HTTPException
from . import schemas, model
from .database import engine ,SessionLocal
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


@app.get("/blog")
def all(db:Session=Depends(get_db)):
    blogs = db.query(model.Blog).all
    return blogs

@app.get("/blog/{id}",status_code=status.HTTP_201_CREATED)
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
