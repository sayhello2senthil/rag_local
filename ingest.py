# ingest.py

"""
This file handles the entire document ingestion pipeline:

File
 ↓
Extract text
 ↓
Chunk text
 ↓
Create embeddings
 ↓
Store in vector database
"""

import uuid
from pypdf import PdfReader
from vector_store import get_collection, create_embedding
from vector_store import get_collection

def extract_text_from_pdf(file_path):
    """
    Extracts text from a PDF file.
    """

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text() + "\n"

    return text


def chunk_text(text, chunk_size=500, overlap=100):
    """
    Break large text into smaller chunks.

    chunk_size = size of each text chunk
    overlap = overlapping characters between chunks
    """

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def store_chunks(collection_name, filename, chunks):
    """
    Store chunks and embeddings inside Chroma.
    """

    collection = get_collection(collection_name)
        # Check if document already exists
    existing = collection.get(
        where={"source": filename}
    )

    if existing["ids"]:
        print(f"Document '{filename}' already exists in collection '{collection_name}'. Skipping ingestion.")
        return


    for i, chunk in enumerate(chunks):

        embedding = create_embedding(chunk)

        collection.add(
            ids=[str(uuid.uuid4())],

            embeddings=[embedding],

            documents=[chunk],

            metadatas=[{
                "source": filename,
                "chunk": i
            }]
        )


def ingest_document(file_path, filename, collection_name):
    """
    Full ingestion pipeline.
    """

    print("Extracting text from document...")

    text = extract_text_from_pdf(file_path)

    print("Chunking document...")

    chunks = chunk_text(text)

    print(f"Total chunks created: {len(chunks)}")

    print("Generating embeddings and storing in Chroma...")

    store_chunks(collection_name, filename, chunks)

    print("Document successfully ingested.")