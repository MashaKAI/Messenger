from pydantic import BaseModel
from typing import Optional

class Conversation(BaseModel):
    id: Optional[str] = None
    type: str  # 'direct' or 'group'
