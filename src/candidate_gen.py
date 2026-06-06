import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
import faiss

class CandidateGenerator:
    def __init__(self, data_frame: pd.DataFrame):
        self.df = data_frame
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2))
        self.index = None

    def build_faiss_index(self):
        descriptions = self.df["description"].fillna("").tolist()
        tfidf_matrix = self.vectorizer.fit_transform(descriptions).toarray().astype("float32")
        
        dimension = tfidf_matrix.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(tfidf_matrix)

    def get_nearest_candidates(self, item_vector: np.ndarray, top_n: int = 5) -> list:
        if self.index is None:
            raise ValueError("FAISS Index has not been constructed yet.")
        
        _, indices = self.index.search(item_vector.astype("float32"), top_n)
        return indices[0].tolist()