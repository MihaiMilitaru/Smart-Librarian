import chromadb
from chromadb.utils import embedding_functions
from ..config import OPENAI_API_KEY, CHROMA_COLLECTION, EMBEDDING_MODEL

class BookVectorStore:
    def __init__(self):
        self.client = chromadb.Client()
        self.embedding_func = embedding_functions.OpenAIEmbeddingFunction(
            api_key=OPENAI_API_KEY,
            model_name=EMBEDDING_MODEL,
        )
        self.collection = self.client.create_collection(
            name=CHROMA_COLLECTION,
            embedding_function=self.embedding_func,
        )

    def add_book(self, idx: int, title: str, summary: str):
        self.collection.add(ids=[str(idx)], documents=[summary], metadatas=[{"title": title}])

    def query(self, text: str, n_results: int = 2):
        return self.collection.query(query_texts=[text], n_results=n_results)
