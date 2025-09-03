from fastapi import APIRouter
from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from .. import  database, models 

from fastapi.security import OAuth2PasswordRequestForm
from . import token
from ..hashing import Hash


router = APIRouter(
    prefix="/login",
    tags=["Authentication"]
)

@router.post("/")
async def login(request: OAuth2PasswordRequestForm =Depends(), db: Session=Depends(database.get_db)):

    user = db.query(models.User).filter(models.User.email == request.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid Credentials")
    
    if not Hash.verify(request.password, user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Incorrect Password ")
    
    #generate jwt token and return

  
    access_token = token.create_access_token(
        data={"sub": user.email}, 
    )
    return {"access_token":access_token, "token_type":"bearer"}
