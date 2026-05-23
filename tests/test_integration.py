import pytest
from fastapi.testclient import TestClient
from main import app
from storage.database import db
import os

@pytest.fixture(autouse=True)
def setup_test_db():
    # Use a test database
    db.db_path = "test_messenger.db"
    db.init_db()
    yield
    # Cleanup
    if os.path.exists("test_messenger.db"):
        os.remove("test_messenger.db")

client = TestClient(app)

def test_messenger_flow():
    # 1. Create user A
    response = client.post("/users", json={"name": "Alice"})
    assert response.status_code == 200
    user_a = response.json()
    assert "id" in user_a
    
    # 2. Create user B
    response = client.post("/users", json={"name": "Bob"})
    assert response.status_code == 200
    user_b = response.json()
    assert "id" in user_b
    
    # 3. Create a conversation
    response = client.post("/conversations", json={"type": "direct"})
    assert response.status_code == 200
    conversation = response.json()
    assert "id" in conversation
    
    conv_id = conversation["id"]
    
    # 4. Send a message from A to B
    response = client.post("/messages", json={
        "conversationId": conv_id,
        "senderId": user_a["id"],
        "text": "Hello Bob!"
    })
    assert response.status_code == 200
    message = response.json()
    assert "id" in message
    assert message["text"] == "Hello Bob!"
    
    # 5. Retrieve message history
    response = client.get(f"/conversations/{conv_id}/messages")
    assert response.status_code == 200
    messages = response.json()
    
    # 6. Verify that the message exists
    assert len(messages) == 1
    assert messages[0]["id"] == message["id"]
    assert messages[0]["text"] == "Hello Bob!"
    
    # Test error handling: User does not exist
    response = client.post("/messages", json={
        "conversationId": conv_id,
        "senderId": "nonexistent_user",
        "text": "Fail"
    })
    assert response.status_code == 400
    assert "User does not exist" in response.json()["detail"]
    
    # Test error handling: Empty message
    response = client.post("/messages", json={
        "conversationId": conv_id,
        "senderId": user_a["id"],
        "text": ""
    })
    assert response.status_code == 400
    assert "Empty message" in response.json()["detail"]
    
    # Test error handling: Invalid conversation
    response = client.post("/messages", json={
        "conversationId": "nonexistent_conv",
        "senderId": user_a["id"],
        "text": "Fail"
    })
    assert response.status_code == 400
    assert "Invalid conversation" in response.json()["detail"]
