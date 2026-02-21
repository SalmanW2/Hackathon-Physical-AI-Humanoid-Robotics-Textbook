import faiss
import numpy as np
from typing import List, Dict, Any, Optional
import pickle
import os
from backend.src.models.textbook_content import TextbookContent

class VectorStoreService:
    def __init__(self, dimension: int = 1536):  # Default dimension for OpenAI embeddings
        self.dimension = dimension
        self.index = faiss.IndexFlatL2(dimension)
        self.content_map = {}  # Maps index to TextbookContent objects
        self.current_index = 0

    def add_content(self, content: TextbookContent):
        """Add textbook content to the vector store"""
        if content.embedding is not None:
            # Convert embedding to numpy array and reshape for FAISS
            embedding_array = np.array(content.embedding).astype('float32').reshape(1, -1)

            # Add to FAISS index
            self.index.add(embedding_array)

            # Store mapping from index to content
            self.content_map[self.current_index] = content
            self.current_index += 1

    def search_similar(self, query_embedding: List[float], k: int = 5) -> List[TextbookContent]:
        """Search for similar content based on query embedding"""
        if len(query_embedding) != self.dimension:
            raise ValueError(f"Query embedding dimension {len(query_embedding)} does not match store dimension {self.dimension}")

        query_array = np.array(query_embedding).astype('float32').reshape(1, -1)

        # Perform similarity search
        distances, indices = self.index.search(query_array, k)

        # Retrieve content objects for the found indices
        results = []
        for idx in indices[0]:
            if idx != -1 and idx in self.content_map:  # -1 indicates no result
                results.append(self.content_map[idx])

        return results

    def save_to_disk(self, filepath: str):
        """Save the vector store to disk"""
        # Save FAISS index
        faiss.write_index(self.index, f"{filepath}.index")

        # Save content map
        with open(f"{filepath}.map", 'wb') as f:
            pickle.dump(self.content_map, f)

    def load_from_disk(self, filepath: str):
        """Load the vector store from disk"""
        # Load FAISS index
        self.index = faiss.read_index(f"{filepath}.index")

        # Load content map
        with open(f"{filepath}.map", 'rb') as f:
            self.content_map = pickle.load(f)

        # Update current index to the max index in the map
        if self.content_map:
            self.current_index = max(self.content_map.keys()) + 1
        else:
            self.current_index = 0