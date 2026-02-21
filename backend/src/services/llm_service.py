import asyncio
from typing import List, Tuple
from backend.src.models.textbook_content import TextbookContent
from backend.src.config import config
import openai

class LLMService:
    def __init__(self):
        # Initialize API key from config
        if config.OPENAI_API_KEY:
            openai.api_key = config.OPENAI_API_KEY
        else:
            raise ValueError("OpenAI API key not configured")

    async def generate_response(self, query: str, context: List[TextbookContent]) -> Tuple[str, List[str]]:
        """
        Generate a response using the LLM with provided context
        """
        try:
            # Prepare context from textbook content
            context_str = "\n".join([f"Source: {content.source_ref}\nContent: {content.text}" for content in context])

            # Create the prompt with context
            prompt = f"""
            You are an AI assistant for the Physical AI & Humanoid Robotics textbook.
            Answer the user's question based only on the provided textbook content.

            Textbook Content:
            {context_str}

            User Question: {query}

            Please provide a concise, accurate answer based only on the textbook content.
            If the answer cannot be found in the provided content, say so clearly.
            """

            # Call OpenAI API
            response = await openai.ChatCompletion.acreate(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=500,
                temperature=0.7
            )

            # Extract the response text
            response_text = response.choices[0].message.content.strip()

            # Extract citations (sources used)
            citations = list(set([content.source_ref for content in context]))

            return response_text, citations

        except Exception as e:
            raise Exception(f"Error generating response: {str(e)}")