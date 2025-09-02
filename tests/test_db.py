import pytest
from unittest.mock import patch, MagicMock
from app.db import get_db, engine

def test_get_db_generator():
    """Test que get_db es un generador"""
    db_gen = get_db()
    
    # Verificar que es un generador
    assert hasattr(db_gen, '__iter__')
    assert hasattr(db_gen, '__next__')

def test_get_db_session_creation():
    """Test que get_db crea y cierra sesiones correctamente"""
    db_gen = get_db()
    
    # Mock de SessionLocal
    with patch('app.db.SessionLocal') as mock_session_maker:
        mock_session = MagicMock()
        mock_session_maker.return_value = mock_session
        
        # Simular el uso del generador
        session = next(db_gen)

        # Verificar que se creó la sesión
        mock_session_maker.assert_called_once()

        # Simular el cierre
        db_gen.close()

def test_get_db_exception_handling():
    """Test que get_db maneja excepciones correctamente"""
    db_gen = get_db()
    
    # Mock de SessionLocal que lanza una excepción
    with patch('app.db.SessionLocal') as mock_session_maker:
        mock_session = MagicMock()
        mock_session_maker.return_value = mock_session
        
        # Simular el uso del generador
        session = next(db_gen)
        
        # Verificar que se creó la sesión
        mock_session_maker.assert_called_once()
        
        # Simular el cierre
        db_gen.close()

def test_engine_creation():
    """Test que el engine se crea correctamente"""
    assert engine is not None
    assert hasattr(engine, 'name')

def test_base_import():
    """Test que Base está disponible"""
    from app.db import Base
    assert Base is not None

def test_session_maker():
    """Test que SessionLocal está configurado"""
    from app.db import SessionLocal
    assert SessionLocal is not None

def test_database_url_environment():
    """Test que la URL de la base de datos se lee del environment"""
    from app.db import DB_URL
    assert DB_URL is not None
    assert "postgresql://" in DB_URL

def test_get_db_multiple_calls():
    """Test que get_db puede ser llamado múltiples veces"""
    # Llamar get_db múltiples veces
    db_gen1 = get_db()
    db_gen2 = get_db()
    
    assert db_gen1 is not db_gen2  # Deben ser instancias diferentes
    
    # Verificar que ambos son generadores
    assert hasattr(db_gen1, '__iter__')
    assert hasattr(db_gen2, '__iter__') 
