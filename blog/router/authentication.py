from fastapi import APIRouter,Depends
from .. import schemas, database
router = APIRouter(tags=['Authentication'])
from sqlalchemy.orm import Session

@router.post("/login")
def login(request:schemas.login,db:Session=Depends(get_db)):
    user = db.query(models.User).filter(models.user.email ==request.username)
    if not user:
        raise HTTPException(status.HTTP_404_NOT_FOUND,details=f"Blog with id {id} not found")

# jwt things 
    if hash.verify(user.password,request.password)
        raise HTTPException(status.HTTP_404_NOT_FOUND,details=f"incorrect password")
    #generate jwt token
    
    return user

