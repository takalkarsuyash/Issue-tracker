from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.schemas.user import UserCreate
from app.repositories import user_repo

def create_user(db: Session, data: UserCreate):
    # Check if exists
    if user_repo.get_user_by_email(db, data.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    
    user = user_repo.create_user(db, name=data.name, email=data.email)
    db.commit()
    return user
