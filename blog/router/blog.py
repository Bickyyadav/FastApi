from fastapi import APIRouter
from .. import schemas

router = APIRouter()

@router.get("/blog")
def all(db:Session=Depends(get_db)):
    blogs = db.query(model.Blog).all()
    return blogs