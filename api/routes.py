from fastapi import APIRouter, HTTPException
from models.user import User
from models.conversation import Conversation
from models.message import Message
from services.message_service import message_service
from pydantic import BaseModel

router = APIRouter()

class UserCreate(BaseModel):
    name: str

class ConversationCreate(BaseModel):
    type: str

class MessageCreate(BaseModel):
    conversationId: str
    senderId: str
    text: str

@router.post("/users", response_model=User)
def create_user(user: UserCreate):
    return message_service.create_user(user.name)

@router.post("/conversations", response_model=Conversation)
def create_conversation(conv: ConversationCreate):
    return message_service.create_conversation(conv.type)

@router.post("/messages", response_model=Message)
def send_message(msg: MessageCreate):
    try:
        return message_service.send_message(msg.conversationId, msg.senderId, msg.text)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/conversations/{conversation_id}/messages", response_model=list[Message])
def get_messages(conversation_id: str):
    return message_service.get_messages(conversation_id)
