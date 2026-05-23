# Minimal Messenger API

This is a functional prototype of a messenger system implemented for Laboratory Work 2.

## Technologies
- **Python 3**
- **FastAPI** for HTTP API
- **SQLite** for message persistence
- **Pytest** for integration testing

## Project Structure
```
/api         # API routes
/models      # Pydantic data models
/services    # Business logic (MessageService)
/storage     # Database connection and initialization
/tests       # Integration tests
main.py      # Application entry point
```

## How to Run

1. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the server:
   ```bash
   python main.py
   ```
   Or using uvicorn:
   ```bash
   uvicorn main:app --reload
   ```

The API will be available at `http://localhost:8000`. You can also view the interactive documentation at `http://localhost:8000/docs`.

## Running Tests
Run the integration tests using pytest:
```bash
pytest
```

## Postman Testing
A Postman collection `postman_collection.json` is included. You can import this into Postman to test the API endpoints:
1. Create a User (Alice)
2. Create a User (Bob)
3. Create a Conversation
4. Send a Message (replace IDs with the ones returned in previous steps)
5. Get Messages (replace Conversation ID)

## Defense Questions Addressed
1. **How does your system ensure that messages are not lost?**
   - Messages are stored persistently in a SQLite database (`messenger.db`). Data is saved to the disk.
2. **What happens if the recipient is offline?**
   - Messages are stored in the database regardless of recipient status. The recipient can retrieve them later by querying `/conversations/{id}/messages`.
3. **How are messages uniquely identified?**
   - We use UUID (Universally Unique Identifier) generated via Python's `uuid.uuid4()` for `messageId`, `userId`, and `conversationId`.
4. **What errors may occur when sending a message?**
   - User does not exist (returns 400 Bad Request)
   - Empty message (returns 400 Bad Request)
   - Invalid conversation (returns 400 Bad Request)
5. **How would your system change to support 1 million users?**
   - Switch from SQLite to a more robust database like PostgreSQL or a NoSQL database like MongoDB/Cassandra.
   - Introduce caching (e.g., Redis) for frequently accessed data like active conversations.
   - Scale out the API layer using load balancing.
   - Use message queues (e.g., RabbitMQ, Kafka) for asynchronous message delivery.
