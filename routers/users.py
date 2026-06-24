from fastapi import APIRouter , Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schemas.user import UserCreate, UserResponse , MessageResponse
from models.user import User 
 

router = APIRouter()

@router.get("/users", response_model=list[UserResponse])
def get_users(db: Session = Depends(get_db)) :
    return db.query(User).all()


@router.get("/users/{user_id}", response_model=list[UserResponse])
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur introuvable")

    return user


@router.post("/users", response_model=list[UserResponse])
def create_user(user: UserCreate, db: Session = Depends(get_db)):

    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=409, detail="Email déjà utilisé")

    new_user = User(
        name=user.name,
        age=user.age,
        email=user.email
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@router.put("/users/{user_id}", response_model=UserResponse)
def replace_user(user_id: int, updated_user: UserCreate, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="Utilisateur introuvable"
        )

    user.name = updated_user.name
    user.age = updated_user.age
    user.email = updated_user.email

    db.commit()
    db.refresh(user)

    return user



@router.delete("/users/{user_id}", response_model=MessageResponse)
def delete_user(user_id: int, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="Utilisateur introuvable")

    db.delete(user)
    db.commit()

    return {"message": "Utilisateur supprimé"}