import faiss
import numpy as np
import pickle
import os
from typing import List, Tuple

class SimilaritySearchEngine:
    def __init__(self, embedding_dim=128):
        self.embedding_dim = embedding_dim
        self.index = None
        self.image_paths = []
        self.embeddings = None
    
    def build_index(self, embeddings: np.ndarray, image_paths: List[str]):
        """Build FAISS index from embeddings"""
        self.embeddings = embeddings.astype('float32')
        self.image_paths = image_paths
        
        # Create FAISS index (L2 distance)
        self.index = faiss.IndexFlatL2(self.embedding_dim)
        self.index.add(self.embeddings)
        
        print(f"Built FAISS index with {len(image_paths)} images")
    
    def search(self, query_embedding: np.ndarray, k: int = 10) -> List[Tuple[str, float]]:
        """Search for similar images"""
        if self.index is None:
            raise ValueError("Index not built. Call build_index first.")
        
        query_embedding = query_embedding.astype('float32').reshape(1, -1)
        
        # Search for k nearest neighbors
        distances, indices = self.index.search(query_embedding, k)
        
        results = []
        for i, (distance, idx) in enumerate(zip(distances[0], indices[0])):
            if idx < len(self.image_paths):
                # Convert L2 distance to similarity score (0-1)
                similarity = 1.0 / (1.0 + distance)
                results.append((self.image_paths[idx], similarity))
        
        return results
    
    def save_index(self, index_path: str, metadata_path: str):
        """Save FAISS index and metadata"""
        if self.index is None:
            raise ValueError("No index to save")
        
        # Save FAISS index
        faiss.write_index(self.index, index_path)
        
        # Save metadata
        metadata = {
            'image_paths': self.image_paths,
            'embedding_dim': self.embedding_dim,
            'embeddings': self.embeddings
        }
        
        with open(metadata_path, 'wb') as f:
            pickle.dump(metadata, f)
        
        print(f"Saved index to {index_path} and metadata to {metadata_path}")
    
    def load_index(self, index_path: str, metadata_path: str):
        """Load FAISS index and metadata"""
        if not os.path.exists(index_path) or not os.path.exists(metadata_path):
            raise FileNotFoundError("Index or metadata file not found")
        
        # Load FAISS index
        self.index = faiss.read_index(index_path)
        
        # Load metadata
        with open(metadata_path, 'rb') as f:
            metadata = pickle.load(f)
        
        self.image_paths = metadata['image_paths']
        self.embedding_dim = metadata['embedding_dim']
        self.embeddings = metadata['embeddings']
        
        print(f"Loaded index with {len(self.image_paths)} images")