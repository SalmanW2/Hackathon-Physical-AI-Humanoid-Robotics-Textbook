from fastapi import APIRouter, HTTPException
from typing import Dict, Any
import uuid

from backend.src.models.chatbot_query import ChatbotQuery
from backend.src.models.chatbot_response import ChatbotResponse
from backend.src.services.chatbot_service import ChatbotService

router = APIRouter(prefix="/api/chatbot", tags=["chatbot"])

# Initialize the chatbot service
chatbot_service = ChatbotService()

@router.post("/query", response_model=ChatbotResponse)
async def chatbot_query(query_data: ChatbotQuery):
    """
    Submit a query to the chatbot
    """
    try:
        # Process the query through the chatbot service
        response = await chatbot_service.process_query(query_data)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))