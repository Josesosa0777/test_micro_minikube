from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import get_db, Base, engine
from app.models import AccountCreate, Account, AccountResponse
from app.services import create_account, transfer, get_accounts, get_account
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title="Banking Microservice", lifespan=lifespan)

@app.post("/accounts/", response_model=AccountResponse)
def api_create_account(account: AccountCreate, db: Session = Depends(get_db)):
    return create_account(db, account)

@app.get("/accounts/", response_model=list[AccountResponse])
def api_get_accounts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_accounts(db, skip=skip, limit=limit)

@app.get("/accounts/{account_id}", response_model=AccountResponse)
def api_get_account(account_id: int, db: Session = Depends(get_db)):
    account = get_account(db, account_id)
    if account is None:
        raise HTTPException(status_code=404, detail="Account not found")
    return account

@app.post("/transfer/")
def api_transfer(from_id: int, to_id: int, amount: float, db: Session = Depends(get_db)):
    success = transfer(db, from_id, to_id, amount)
    if not success:
        raise HTTPException(status_code=400, detail="Transfer failed")
    return {"status": "success"}
