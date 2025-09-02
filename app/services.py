from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models import Account, AccountCreate

def create_account(db: Session, account: AccountCreate) -> Account:
    db_account = Account(name=account.name, balance=account.balance)
    db.add(db_account)
    db.commit()
    db.refresh(db_account)
    return db_account

def get_accounts(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Account).offset(skip).limit(limit).all()

def get_account(db: Session, account_id: int):
    return db.query(Account).filter(Account.id == account_id).first()

def transfer(db: Session, from_id: int, to_id: int, amount: float) -> bool:
    from_acc = db.query(Account).filter(Account.id == from_id).first()
    to_acc = db.query(Account).filter(Account.id == to_id).first()

    if not from_acc or not to_acc or from_acc.balance < amount:
        return False

    from_acc.balance -= amount
    to_acc.balance += amount
    db.commit()
    return True
