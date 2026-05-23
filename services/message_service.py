import uuid
from datetime import datetime, timezone
from models.user import User
from models.conversation import Conversation
from models.message import Message
from storage.database import db

class MessageService:
    def create_user(self, name: str) -> User:
        user_id = str(uuid.uuid4())
        with db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('INSERT INTO users (id, name) VALUES (?, ?)', (user_id, name))
            conn.commit()
        return User(id=user_id, name=name)

    def create_conversation(self, type: str) -> Conversation:
        conv_id = str(uuid.uuid4())
        with db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('INSERT INTO conversations (id, type) VALUES (?, ?)', (conv_id, type))
            conn.commit()
        return Conversation(id=conv_id, type=type)

    def send_message(self, conversation_id: str, sender_id: str, text: str) -> Message:
        if not text:
            raise ValueError("Empty message")
        
        with db.get_connection() as conn:
            cursor = conn.cursor()
            
            # Check if user exists
            cursor.execute('SELECT id FROM users WHERE id = ?', (sender_id,))
            if not cursor.fetchone():
                raise ValueError("User does not exist")
            
            # Check if conversation exists
            cursor.execute('SELECT id FROM conversations WHERE id = ?', (conversation_id,))
            if not cursor.fetchone():
                raise ValueError("Invalid conversation")
                
            msg_id = str(uuid.uuid4())
            created_at = datetime.now(timezone.utc).isoformat()
            
            cursor.execute('''
                INSERT INTO messages (id, conversationId, senderId, text, createdAt)
                VALUES (?, ?, ?, ?, ?)
            ''', (msg_id, conversation_id, sender_id, text, created_at))
            conn.commit()
            
        return Message(id=msg_id, conversationId=conversation_id, senderId=sender_id, text=text, createdAt=created_at)

    def get_messages(self, conversation_id: str) -> list[Message]:
        with db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT id, conversationId, senderId, text, createdAt FROM messages WHERE conversationId = ? ORDER BY createdAt ASC', (conversation_id,))
            rows = cursor.fetchall()
            
            messages = []
            for row in rows:
                messages.append(Message(
                    id=row[0],
                    conversationId=row[1],
                    senderId=row[2],
                    text=row[3],
                    createdAt=row[4]
                ))
            return messages

message_service = MessageService()
