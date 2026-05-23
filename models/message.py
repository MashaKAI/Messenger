from pydantic import BaseModel
from typing import Optional

class Message(BaseModel):
    id: Optional[str] = None
    conversationId: str
    senderId: str
    text: str
    createdAt: Optional[str] = None
