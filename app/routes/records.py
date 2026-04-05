from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas
from app.dependencies import get_db, require_role

router = APIRouter(prefix="/records", tags=["Records"])


@router.post("/", dependencies=[Depends(require_role(["admin"]))])
def create_record(record: schemas.RecordCreate, db: Session = Depends(get_db)):
    new_record = models.Record(**record.dict())
    db.add(new_record)
    db.commit()
    return {"msg": "Record created"}


@router.get("/")
def get_records(db: Session = Depends(get_db)):
    return db.query(models.Record).all()