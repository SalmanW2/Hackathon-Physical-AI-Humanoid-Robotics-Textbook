from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ChatbotQuery(BaseModel):
    query_text: str
    timestamp: datetime = datetime.now()
    user_session_id: Optional[str] = None