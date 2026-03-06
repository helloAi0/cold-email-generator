import pandas as pd
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

class Portfolio:
    def __init__(self, file_path="resource/portfolio_dataset.csv"):
        self.file_path = file_path
        self.data = pd.read_csv(file_path)
        # 2026 standard: all-MiniLM-L6-v2 is small, fast, and runs locally
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.index = None

    def load_portfolio(self):
        # Convert Techstack column into vector embeddings
        if self.index is None:
            embeddings = self.model.encode(self.data["Techstack"].tolist())
            dimension = embeddings.shape[1]
            
            # Create a FAISS index
            self.index = faiss.IndexFlatL2(dimension)
            self.index.add(np.array(embeddings).astype('float32'))

    def query_links(self, skills):
        if not self.index:
            self.load_portfolio()
            
        # Convert search skills into a vector
        query_text = " ".join(skills) if isinstance(skills, list) else skills
        query_vector = self.model.encode([query_text]).astype('float32')
        
        # Search the top 2 closest matches
        distances, indices = self.index.search(query_vector, k=2)
        
        relevant_links = []
        for idx in indices[0]:
            if idx != -1: # Ensure match was found
                relevant_links.append({"links": self.data.iloc[idx]["Portfolio_Link"]})
        
        return relevant_links