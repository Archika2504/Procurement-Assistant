"""Rebuild the FAISS policy index: python -m procurement_assistant.rag.build_vector_store"""
from .rag_service import build_vector_store

if __name__ == "__main__":
    build_vector_store()
