from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models import Record
from app.dependencies import get_db, require_role

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/summary", dependencies=[Depends(require_role(["analyst", "admin"]))])
def get_summary(db: Session = Depends(get_db)):
    records = db.query(Record).all()

    income = sum(r.amount for r in records if r.type == "income")
    expense = sum(r.amount for r in records if r.type == "expense")

    return {
        "total_income": income,
        "total_expense": expense,
        "net_balance": income - expense
    }