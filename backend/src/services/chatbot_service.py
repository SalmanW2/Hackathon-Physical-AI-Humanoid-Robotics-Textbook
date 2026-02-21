import asyncio
from typing import List
from backend.src.models.chatbot_query import ChatbotQuery
from backend.src.models.chatbot_response import ChatbotResponse
from backend.src.services.vector_search import VectorSearchService
from backend.src.services.llm_service import LLMService
from backend.src.services.session_service import SessionService

class ChatbotService:
    def __init__(self):
        self.vector_search = VectorSearchService()
        self.llm_service = LLMService()
        self.session_service = SessionService()

    async def process_query(self, query_data: ChatbotQuery) -> ChatbotResponse:
        """
        Process a chatbot query and return a response
        """
        try:
            # Retrieve relevant textbook content using vector search
            relevant_content = await self.vector_search.search_relevant_content(query_data.query_text)

            # Generate response using LLM with textbook context
            response_text, citations = await self.llm_service.generate_response(
                query_data.query_text,
                relevant_content
            )

            # Create and return the response
            response = ChatbotResponse(
                response_text=response_text,
                source_citations=citations,
                is_relevant=True
            )

            # Store the query-response pair in session
            await self.session_service.store_interaction(
                query_data.user_session_id or str(uuid.uuid4()),
                query_data,
                response
            )

            return response

        except Exception as e:
            return ChatbotResponse(
                response_text="I apologize, but I encountered an error processing your request.",
                is_relevant=False,
                error_message=str(e)
            )