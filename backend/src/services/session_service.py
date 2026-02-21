import asyncio
import uuid
from typing import Dict, List
from datetime import datetime
from backend.src.models.chatbot_query import ChatbotQuery
from backend.src.models.chatbot_response import ChatbotResponse

class SessionService:
    def __init__(self):
        # In-memory storage for sessions (in production, use a database)
        self.sessions: Dict[str, List[Dict]] = {}

    async def store_interaction(self, session_id: str, query: ChatbotQuery, response: ChatbotResponse):
        """
        Store a query-response interaction in a session
        """
        if session_id not in self.sessions:
            self.sessions[session_id] = []

        interaction = {
            "query": query,
            "response": response,
            "timestamp": datetime.now()
        }

        self.sessions[session_id].append(interaction)

    async def get_session_history(self, session_id: str) -> List[Dict]:
        """
        Retrieve the history of interactions for a session
        """
        return self.sessions.get(session_id, [])