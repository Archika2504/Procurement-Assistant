from pathlib import Path

from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS


load_dotenv()


# ============================================================
# PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[3]

POLICY_DIR = BASE_DIR / "policies"
VECTOR_STORE_DIR = BASE_DIR / "vector_store"


# ============================================================
# CONFIGURATION
# ============================================================

EMBEDDING_MODEL = "text-embedding-3-small"

CHUNK_SIZE = 800
CHUNK_OVERLAP = 150

DEFAULT_TOP_K = 4


# ============================================================
# EMBEDDINGS
# ============================================================

embeddings = OpenAIEmbeddings(
    model=EMBEDDING_MODEL
)


# ============================================================
# DOCUMENT LOADING
# ============================================================

def load_documents():
    """
    Load all PDF policy documents from the policy directory.
    """

    pdf_files = list(
        POLICY_DIR.glob("*.pdf")
    )

    if not pdf_files:
        raise FileNotFoundError(
            f"No PDF policy documents found in {POLICY_DIR}"
        )

    documents = []

    for pdf_file in pdf_files:

        print(
            f"Loading policy: {pdf_file.name}"
        )

        loader = PyPDFLoader(
            str(pdf_file)
        )

        docs = loader.load()

        for doc in docs:

            doc.metadata["source"] = pdf_file.name

        documents.extend(docs)

    print(
        f"Loaded {len(documents)} pages "
        f"from {len(pdf_files)} PDF(s)."
    )

    return documents


# ============================================================
# DOCUMENT CHUNKING
# ============================================================

def split_documents(documents):
    """
    Split policy documents into overlapping chunks.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    chunks = splitter.split_documents(
        documents
    )

    print(
        f"Created {len(chunks)} chunks."
    )

    return chunks


# ============================================================
# BUILD VECTOR STORE
# ============================================================

def build_vector_store():
    """
    Load policy PDFs, split them into chunks,
    generate embeddings, and save the FAISS index.
    """

    print("\nBuilding policy vector store...")

    documents = load_documents()

    chunks = split_documents(
        documents
    )

    print("Creating embeddings...")

    vector_store = FAISS.from_documents(
        chunks,
        embeddings
    )

    VECTOR_STORE_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    vector_store.save_local(
        str(VECTOR_STORE_DIR)
    )

    print(
        f"Vector store saved to {VECTOR_STORE_DIR}"
    )

    return vector_store


# ============================================================
# LOAD VECTOR STORE
# ============================================================

_vector_store = None


def load_vector_store():
    """
    Load the FAISS vector store.

    The vector store is cached in memory so that
    FAISS is not loaded from disk for every query.
    """

    global _vector_store

    if _vector_store is not None:
        return _vector_store

    index_file = VECTOR_STORE_DIR / "index.faiss"

    if not index_file.exists():

        raise FileNotFoundError(
            "FAISS vector store does not exist. "
            "Run build_vector_store() first."
        )

    _vector_store = FAISS.load_local(
        str(VECTOR_STORE_DIR),
        embeddings,
        allow_dangerous_deserialization=True
    )

    print("FAISS vector store loaded.")

    return _vector_store


# ============================================================
# POLICY SEARCH
# ============================================================

def search_policy(
    query: str,
    k: int = DEFAULT_TOP_K
):
    """
    Search the policy vector store for relevant chunks.
    """

    if not query or not query.strip():

        raise ValueError(
            "Policy search query cannot be empty."
        )

    print("\n🔎 RAG SEARCH CALLED")
    print(f"Query: {query}")

    vector_store = load_vector_store()

    results = vector_store.similarity_search(
        query,
        k=k
    )

    print(
        f"Retrieved {len(results)} policy chunks."
    )

    return results


# ============================================================
# POLICY SEARCH WITH SCORES
# ============================================================

def search_policy_with_scores(
    query: str,
    k: int = DEFAULT_TOP_K
):
    """
    Search policy documents and return similarity scores.

    Useful for debugging retrieval quality.
    """

    if not query or not query.strip():

        raise ValueError(
            "Policy search query cannot be empty."
        )

    vector_store = load_vector_store()

    results = vector_store.similarity_search_with_score(
        query,
        k=k
    )

    return results


# ============================================================
# FORMAT RESULTS
# ============================================================

def format_policy_results(results):
    """
    Convert LangChain documents into simple dictionaries.
    """

    formatted = []

    for document in results:

        formatted.append(
            {
                "content": document.page_content,
                "source": document.metadata.get(
                    "source"
                ),
                "page": document.metadata.get(
                    "page"
                )
            }
        )

    return formatted


# ============================================================
# REBUILD VECTOR STORE
# ============================================================

def rebuild_vector_store():
    """
    Rebuild the policy vector store from the
    current PDF documents.
    """

    global _vector_store

    _vector_store = None

    return build_vector_store()


# # ============================================================
# # TEST
# # ============================================================

# if __name__ == "__main__":

#     build_vector_store()

#     query = input(
#         "\nAsk about procurement policy: "
#     )

#     results = search_policy(
#         query=query
#     )

#     formatted_results = format_policy_results(
#         results
#     )

#     print("\nRelevant policy:\n")

#     for result in formatted_results:

#         print(
#             f"Source: {result['source']}"
#         )

#         print(
#             f"Page: {result['page']}"
#         )

#         print(
#             result["content"]
#         )

#         print(
#             "\n" + "-" * 80 + "\n"   )