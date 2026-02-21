from pydantic import BaseModel
from typing import Dict, Any, Optional
from datetime import datetime

class TextbookContent(BaseModel):
    id: str
    text: str
    embedding: Optional[list] = None  # Vector representation
    source_ref: str
    metadata: Optional[Dict[str, Any]] = {}