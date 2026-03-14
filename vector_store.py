# vector_store.py

"""
This file initializes the vector database and embedding model.
Other parts of the program will import functions from here.
"""

import chromadb
from sentence_transformers import SentenceTransformer

# Load embedding model once at startup
# all-MiniLM-L6-v2 converts text -> vector embeddings
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")


client = chromadb.PersistentClient(path="chroma_db")

# Initialize persistent Chroma database
# This ensures embeddings survive server restarts
# client = chromadb.Client(
#     chromadb.config.Settings(
#         persist_directory="chroma_db"
#     )

# )


def get_collection(collection_name):
    """
    Returns a Chroma collection.
    If it does not exist, it will be created.
    """

    return client.get_or_create_collection(name=collection_name)

def create_embedding(text):
    """
    Convert text into embedding vector.
    """

    return embedding_model.encode(text).tolist()
def list_collections():
    """
    Return list of all collection names.
    """

    cols = client.list_collections()

    return [c.name for c in cols]