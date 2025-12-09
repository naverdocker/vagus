import os
import json
import pytest
from vagus.memory.storage import save_memory, load_memory

@pytest.fixture
def temp_memory_file(tmp_path, mocker):
    # Mock SESSIONS_DIR and DEFAULT_MEMORY_FILE to point to tmp_path
    d = tmp_path / "sessions"
    f = d / "default.jsonl"
    mocker.patch("vagus.memory.storage.SESSIONS_DIR", str(d))
    mocker.patch("vagus.memory.storage.DEFAULT_MEMORY_FILE", str(f))
    return f

def test_save_and_load_memory(temp_memory_file):
    save_memory("Hello", "Hi there")
    history = load_memory()
    
    assert len(history) == 2
    assert history[0] == {"role": "user", "content": "Hello"}
    assert history[1] == {"role": "assistant", "content": "Hi there"}

def test_save_memory_with_metadata(temp_memory_file):
    """Test that metadata is saved correctly to the JSON line."""
    metadata = {"cost": 0.001, "tokens": 100}
    save_memory("Q", "A", metadata=metadata)
    
    # Read raw file to verify metadata persistence
    with open(temp_memory_file, "r") as f:
        line = f.readline()
        data = json.loads(line)
        
    assert data["input"] == "Q"
    assert data["output"] == "A"
    assert data["metadata"] == metadata

def test_load_memory_persistence(temp_memory_file):
    save_memory("Q1", "A1")
    save_memory("Q2", "A2")
    
    history = load_memory()
    assert len(history) == 4
    assert history[0]["content"] == "Q1"
    assert history[2]["content"] == "Q2"

def test_session_file(tmp_path, mocker):
    d = tmp_path / "sessions"
    mocker.patch("vagus.memory.storage.SESSIONS_DIR", str(d))
    
    save_memory("S1", "R1", session="test_session")
    
    session_file = d / "test_session.jsonl"
    assert session_file.exists()
    
    history = load_memory(session="test_session")
    assert len(history) == 2
    assert history[0]["content"] == "S1"