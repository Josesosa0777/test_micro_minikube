from app.services import transfer, create_account, get_accounts, get_account
from app.models import Account, AccountCreate
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db import Base

def test_create_account():
    # Crear una base de datos en memoria separada para este test
    engine = create_engine("sqlite:///:memory:")
    SessionLocal = sessionmaker(bind=engine)
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    account_data = AccountCreate(name="Test Account", balance=100.0)
    
    account = create_account(db, account_data)
    
    assert account.name == "Test Account"
    assert account.balance == 100.0
    assert account.id is not None
    
    db.close()
    engine.dispose()

def test_get_accounts():
    # Crear una base de datos en memoria separada para este test
    engine = create_engine("sqlite:///:memory:")
    SessionLocal = sessionmaker(bind=engine)
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    # Crear múltiples cuentas
    account1 = Account(name="Account1", balance=100.0)
    account2 = Account(name="Account2", balance=200.0)
    account3 = Account(name="Account3", balance=300.0)
    
    db.add_all([account1, account2, account3])
    db.commit()
    
    # Test obtener todas las cuentas
    accounts = get_accounts(db)
    assert len(accounts) == 3
    
    # Test con límite
    accounts_limited = get_accounts(db, limit=2)
    assert len(accounts_limited) == 2
    
    # Test con offset
    accounts_offset = get_accounts(db, skip=1, limit=2)
    assert len(accounts_offset) == 2
    
    db.close()
    engine.dispose()

def test_get_account():
    # Crear una base de datos en memoria separada para este test
    engine = create_engine("sqlite:///:memory:")
    SessionLocal = sessionmaker(bind=engine)
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    # Crear una cuenta
    account = Account(name="Test Account", balance=150.0)
    db.add(account)
    db.commit()
    
    # Test obtener cuenta existente
    retrieved_account = get_account(db, account.id)
    assert retrieved_account is not None
    assert retrieved_account.name == "Test Account"
    assert retrieved_account.balance == 150.0
    
    # Test obtener cuenta inexistente
    non_existent = get_account(db, 999)
    assert non_existent is None
    
    db.close()
    engine.dispose()

def test_transfer():
    # Crear una base de datos en memoria separada para este test
    engine = create_engine("sqlite:///:memory:")
    SessionLocal = sessionmaker(bind=engine)
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    a = Account(name="A1", balance=100.0)
    b = Account(name="B1", balance=50.0)
    db.add_all([a, b])
    db.commit()
    
    assert transfer(db, a.id, b.id, 30.0) is True
    assert db.query(Account).filter(Account.name=="A1").first().balance == 70.0
    assert db.query(Account).filter(Account.name=="B1").first().balance == 80.0
    
    db.close()
    engine.dispose()

def test_transfer_insufficient_funds():
    # Crear una base de datos en memoria separada para este test
    engine = create_engine("sqlite:///:memory:")
    SessionLocal = sessionmaker(bind=engine)
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    a = Account(name="A2", balance=50.0)
    b = Account(name="B2", balance=100.0)
    db.add_all([a, b])
    db.commit()
    
    # Test transferencia con fondos insuficientes
    assert transfer(db, a.id, b.id, 100.0) is False
    
    # Verificar que los balances no cambiaron
    assert db.query(Account).filter(Account.name=="A2").first().balance == 50.0
    assert db.query(Account).filter(Account.name=="B2").first().balance == 100.0
    
    db.close()
    engine.dispose()

def test_transfer_invalid_accounts():
    # Crear una base de datos en memoria separada para este test
    engine = create_engine("sqlite:///:memory:")
    SessionLocal = sessionmaker(bind=engine)
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    a = Account(name="A3", balance=100.0)
    db.add(a)
    db.commit()
    
    # Test transferencia a cuenta inexistente
    assert transfer(db, a.id, 999, 50.0) is False
    assert transfer(db, 999, a.id, 50.0) is False
    
    # Verificar que el balance no cambió
    assert db.query(Account).filter(Account.name=="A3").first().balance == 100.0
    
    db.close()
    engine.dispose()
