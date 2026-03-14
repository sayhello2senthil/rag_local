# retrieval.py

"""
Handles semantic search and retrieval from the vector database.
"""

from vector_store import get_collection, create_embedding


def retrieve_context(collection_name, question, n_results=5):
    """
    Retrieve the most relevant document chunks
    for a given question.
    """

    collection = get_collection(collection_name)

    # Convert question to embedding
    query_embedding = create_embedding(question)

    # Search vector database
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )

    documents = results["documents"][0]
    print("The documents:",documents)

    return documents