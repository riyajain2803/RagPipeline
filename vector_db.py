"""
Vector Database Integration - Chroma
Stores queries and responses for retrieval and context
"""
import chromadb
from datetime import datetime
import uuid

class VectorDB:
    """Vector database for storing queries and responses"""
    
    def __init__(self):
        """Initialize Chroma client"""
        # Use ephemeral client (in-memory)
        self.client = chromadb.EphemeralClient()
        
        # Create collection for storing agent interactions
        self.collection = self.client.get_or_create_collection(
            name="agent_interactions",
            metadata={"hnsw:space": "cosine"}
        )
    
    def store_interaction(self, query: str, response: str, tool_used: str) -> str:
        """
        Store a query-response pair in vector DB
        
        Args:
            query: User query
            response: Agent response
            tool_used: Name of tool used
        
        Returns:
            Interaction ID
        """
        interaction_id = str(uuid.uuid4())
        
        # Combined text for embedding
        combined_text = f"Query: {query}\nResponse: {response}"
        
        self.collection.add(
            ids=[interaction_id],
            documents=[combined_text],
            metadatas=[{
                "query": query,
                "response": response,
                "tool_used": tool_used,
                "timestamp": datetime.now().isoformat()
            }]
        )
        
        return interaction_id
    
    def retrieve_similar(self, query: str, n_results: int = 3):
        """
        Retrieve similar past interactions
        
        Args:
            query: Query to find similar interactions for
            n_results: Number of results to return
        
        Returns:
            List of similar interactions
        """
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        
        if results and results['metadatas']:
            return results['metadatas'][0]
        return []
    
    def get_all_interactions(self):
        """Get all stored interactions"""
        return self.collection.get()


# Global vector DB instance
vector_db = VectorDB()
