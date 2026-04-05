from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas
from app.auth import hash_password
from app.dependencies import get_db, require_role

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    new_user = models.User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password),
        role=user.role
    )
    db.add(new_user)
    db.commit()
    return {"msg": "User created"}


@router.get("/", dependencies=[Depends(require_role(["admin"]))])
def get_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()