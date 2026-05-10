import pytest
from src.core.config import Settings
import os

@pytest.fixture
def mock_settings(monkeypatch):
    monkeypatch.setenv("MLS_USERNAME", "testuser")
    monkeypatch.setenv("MLS_PASSWORD", "testpass")
    monkeypatch.setenv("NTRIES_USERNAME", "testuser2")
    monkeypatch.setenv("NTRIES_PASSWORD", "testpass2")
    monkeypatch.setenv("DATABASE_URL", "postgresql://user:pass@host:port/db")
    # Return a fresh Settings instance that will pick up the monkeypatched env vars
    return Settings()

def test_settings_loaded(mock_settings):
    assert mock_settings.MLS_USERNAME == "testuser"
    assert mock_settings.MLS_PASSWORD == "testpass"
    assert mock_settings.NTRIES_USERNAME == "testuser2"
    assert mock_settings.NTRIES_PASSWORD == "testpass2"
    assert mock_settings.DATABASE_URL == "postgresql://user:pass@host:port/db"
