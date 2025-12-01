"""
ChromaDB Service
Handles storing and retrieving embeddings from ChromaDB
"""
import os
import uuid
from typing import List, Dict, Optional

# Disable telemetry before importing chromadb
os.environ['ANONYMIZED_TELEMETRY'] = 'False'

import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from django.conf import settings


class ChromaService:
    """Service for managing ChromaDB operations"""
    
    def __init__(self):
        # Initialize ChromaDB client
        chroma_path = getattr(settings, 'CHROMA_DB_PATH', None)
        if chroma_path:
            os.makedirs(chroma_path, exist_ok=True)
            # Disable telemetry to avoid connection errors
            self.client = chromadb.PersistentClient(
                path=str(chroma_path),
                settings=Settings(
                    anonymized_telemetry=False,
                    allow_reset=True
                )
            )
        else:
            # Disable telemetry for in-memory client too
            self.client = chromadb.Client(
                settings=Settings(anonymized_telemetry=False)
            )
        
        # Initialize embedding model
        model_name = getattr(settings, 'EMBEDDING_MODEL_NAME', 'all-MiniLM-L6-v2')
        self.embedding_model = SentenceTransformer(model_name)
        self.embedding_dimension = self.embedding_model.get_sentence_embedding_dimension()
    
    def create_collection(self, collection_name: str) -> chromadb.Collection:
        """
        Create or get a ChromaDB collection
        
        Args:
            collection_name: Name of the collection
            
        Returns:
            ChromaDB collection object
        """
        try:
            # Try to get existing collection
            collection = self.client.get_collection(name=collection_name)
        except Exception:
            # Create new collection if it doesn't exist
            collection = self.client.create_collection(
                name=collection_name,
                metadata={"hnsw:space": "cosine"}
            )
        
        return collection
    
    def generate_embeddings(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for a list of texts
        
        Args:
            texts: List of text strings to embed
            
        Returns:
            List of embedding vectors
        """
        if not texts:
            return []
        
        embeddings = self.embedding_model.encode(
            texts,
            show_progress_bar=False,
            convert_to_numpy=False
        )
        
        # Convert to list of lists
        return [emb.tolist() if hasattr(emb, 'tolist') else list(emb) for emb in embeddings]
    
    def add_documents(
        self,
        collection_name: str,
        documents: List[str],
        metadatas: Optional[List[Dict]] = None,
        ids: Optional[List[str]] = None
    ) -> List[str]:
        """
        Add documents to a ChromaDB collection
        
        Args:
            collection_name: Name of the collection
            documents: List of document texts
            metadatas: Optional list of metadata dictionaries
            ids: Optional list of document IDs
            
        Returns:
            List of generated IDs
        """
        if not documents:
            return []
        
        # Get or create collection
        collection = self.create_collection(collection_name)
        
        # Generate embeddings
        embeddings = self.generate_embeddings(documents)
        
        # Generate IDs if not provided
        if ids is None:
            ids = [str(uuid.uuid4()) for _ in documents]
        
        # Prepare metadatas
        if metadatas is None:
            metadatas = [{}] * len(documents)
        
        # Add to collection
        collection.add(
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )
        
        return ids
    
    def query_collection(
        self,
        collection_name: str,
        query_text: str,
        n_results: int = 3
    ) -> Dict:
        """
        Query a collection for similar documents
        
        Args:
            collection_name: Name of the collection
            query_text: Query text to search for
            n_results: Number of results to return
            
        Returns:
            Dictionary with documents, distances, and metadatas
        """
        try:
            collection = self.client.get_collection(name=collection_name)
        except Exception:
            return {
                'documents': [],
                'distances': [],
                'metadatas': [],
                'ids': []
            }
        
        # Generate query embedding
        query_embedding = self.generate_embeddings([query_text])[0]
        
        # Query collection
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        
        return results
    
    def delete_collection(self, collection_name: str) -> bool:
        """
        Delete a ChromaDB collection
        
        Args:
            collection_name: Name of the collection to delete
            
        Returns:
            True if successful
        """
        try:
            self.client.delete_collection(name=collection_name)
            return True
        except Exception:
            return False
    
    def get_collection_count(self, collection_name: str) -> int:
        """
        Get the number of documents in a collection
        
        Args:
            collection_name: Name of the collection
            
        Returns:
            Number of documents
        """
        try:
            collection = self.client.get_collection(name=collection_name)
            return collection.count()
        except Exception:
            return 0

