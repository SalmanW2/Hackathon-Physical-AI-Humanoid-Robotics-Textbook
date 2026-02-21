# Research Findings

## Vector Store Choice

**Decision**: For the simple Vector Store requirement, we will initially use `FAISS` (Facebook AI Similarity Search).

**Rationale**:
-   `FAISS` is a library for efficient similarity search and clustering of dense vectors. It is well-suited for CPU-based applications and offers good performance for in-memory vector storage, which aligns with the "simple Vector Store" requirement for initial book context.
-   It provides a good balance of simplicity and performance for a local, context-retrieval mechanism for the chatbot.
-   It is a mature and widely used library, offering good community support.

**Alternatives considered**:
-   **ChromaDB**: A more comprehensive vector database with client-server architecture, offering persistence and more advanced features. Considered for future scalability but might be overkill for the initial "simple" requirement.
-   **Pinecone/Weaviate (Cloud-based)**: Cloud-native vector databases offering high scalability and managed services. Overkill and unnecessary complexity for a locally run textbook chatbot and introduces external dependencies not explicitly required for a "simple" store.
