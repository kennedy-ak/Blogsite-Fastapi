from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, database, models, Oauth2
from typing import List



router = APIRouter(
    prefix="/blog",
    tags=["Blogs"]
)


@router.get("/", response_model=List[schemas.ShowBlog])
async def get_blogs(db: Session=Depends(database.get_db), current_user: schemas.User=Depends(Oauth2.get_current_user)):
    blogs = db.query(models.Blog).all()
    return blogs


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_blog(request: schemas.Blog, db: Session=Depends(database.get_db),current_user: schemas.User=Depends(Oauth2.get_current_user)):
    new_blog = models.Blog(title=request.title, body=request.body,user_id =current_user, published=request.published)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return new_blog



@router.get("/{id}", response_model=schemas.ShowBlog, status_code=status.HTTP_200_OK)
async def get_blog(id: int, db: Session=Depends(database.get_db),current_user: schemas.User=Depends(Oauth2.get_current_user))-> dict:

    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} is not available")
    return blog


@router.put("/{id}", response_model=schemas.ShowBlog, status_code=status.HTTP_202_ACCEPTED)
async def update_blog(id: int, request: schemas.Blog, db: Session=Depends(database.get_db),current_user: schemas.User=Depends(Oauth2.get_current_user)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                          detail=f"Blog with id {id} is not available")
    
    blog.title = request.title
    blog.body = request.body
    blog.published = request.published
    
    db.commit()
    db.refresh(blog)
    return blog


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT,)
async def delete_blog(id:int, db: Session=Depends(database.get_db),current_user: schemas.User=Depends(Oauth2.get_current_user)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} is not available")
    db.delete(blog)
    db.commit()
    return None