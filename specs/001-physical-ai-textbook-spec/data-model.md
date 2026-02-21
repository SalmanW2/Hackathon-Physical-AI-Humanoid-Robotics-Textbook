# Data Model: Physical AI & Humanoid Robotics Textbook Chatbot

## Entities

### 1. Textbook Content
-   **Description**: The comprehensive corpus of the "Physical AI & Humanoid Robotics" textbook, encompassing all chapters, sections, figures, and associated textual information. This serves as the authoritative knowledge base for the RAG Chatbot.
-   **Fields**:
    -   `id` (string): Unique identifier for a segment of content (e.g., chapter ID, section ID, paragraph hash).
    -   `text` (string): The actual textual content of the segment.
    -   `embedding` (vector): A numerical representation of the text, used for similarity search in the Vector Store.
    -   `source_ref` (string): Reference to the original location in the textbook (e.g., "Chapter 3, Section 2").
    -   `metadata` (JSONB/dict): Additional metadata like keywords, topic, author, last modified date.

### 2. Chatbot Query
-   **Description**: A natural language input from the user, seeking information or clarification related to the textbook content.
-   **Fields**:
    -   `query_text` (string): The raw text of the user's question.
    -   `timestamp` (datetime): When the query was made.
    -   `user_session_id` (string, optional): Identifier for the user's current chat session.

### 3. Chatbot Response
-   **Description**: The AI-generated answer provided by the chatbot, synthesized from retrieved textbook content and the user's query.
-   **Fields**:
    -   `response_text` (string): The generated answer.
    -   `source_citations` (array of strings, optional): List of `source_ref` from `Textbook Content` that were used to formulate the answer.
    -   `timestamp` (datetime): When the response was generated.
    -   `is_relevant` (boolean): Indicates if the answer is directly derived from textbook content.
    -   `error_message` (string, optional): If the chatbot could not answer or an error occurred.
