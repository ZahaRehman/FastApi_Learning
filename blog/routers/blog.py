from fastapi import APIRouter, Depends, status, HTTPException
from .. import Schemas, database, models ,oauth2
from typing import List
from sqlalchemy.orm import Session
from ..repository import blog
# Ensure you correctly assign the dependency function.
get_db = database.get_db



# Instantiate the APIRouter by calling it.
router = APIRouter(
    prefix="/blog",
    tags=['blogs']
)

@router.get('/', response_model=List[Schemas.ShowBlog])
def all(db: Session = Depends(get_db), get_current_user: Schemas.User=Depends(oauth2.get_current_user)):
    return blog.get_all(db)


@router.post('/', status_code=status.HTTP_201_CREATED)
def create(request: Schemas.Blog, db: Session = Depends(get_db), get_current_user: Schemas.User=Depends(oauth2.get_current_user)):
  return blog.create(request, db)



@router.get('/{id}', status_code=200,response_model=Schemas.ShowBlog)
def show(id,  db: Session=Depends(get_db)):
   return blog.show(id, db)


@router.delete('/{id}',status_code=status.HTTP_204_NO_CONTENT)
def destroy(id, db:Session=Depends(get_db)):
    return blog.destroy(id, db)
    
    
@router.put('/{id}', status_code=status.HTTP_202_ACCEPTED)
def update(id, request: Schemas.Blog, db: Session = Depends(get_db)):
    return blog.update(id,request,db)
