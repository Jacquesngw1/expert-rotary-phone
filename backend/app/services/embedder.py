from sentence_transformers import SentenceTransformer

class Embedder:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.model = SentenceTransformer('all-MiniLM-L6-v2')
        return cls._instance

    def encode(self, text: str):
        return self.model.encode([text])[0]
