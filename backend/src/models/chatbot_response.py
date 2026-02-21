from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class ChatbotResponse(BaseModel):
    response_text: str
    source_citations: Optional[List[str]] = []
    timestamp: datetime = datetime.now()
    is_relevant: bool = True
    error_message: Optional[str] = None