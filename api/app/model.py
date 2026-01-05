from sentence_transformers import SentenceTransformer
import time

class SemanticSearchModel:
    _instance = None
    _model = None

    def __new__(cls):
        
        if cls._instance is None:
            start_time = time.time()
            cls._instance = super(SemanticSearchModel, cls).__new__(cls)
            cls._instance._model = SentenceTransformer('all-MiniLM-L6-v2')
        
        return cls._instance
    
    def generate_embedding(self, text):
        vector = self._instance._model.encode(text)
        return vector.tolist()
    
model_service = SemanticSearchModel()