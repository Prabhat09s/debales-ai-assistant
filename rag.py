from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings


def build_db():
    try:
        with open("data.txt", "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print("Run scraper.py first")
        return None

    splitter = CharacterTextSplitter(
        chunk_size=400,
        chunk_overlap=100
    )

    chunks = splitter.split_text(text)

    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    db = Chroma.from_texts(chunks, embeddings)

    return db


def retrieve(db, query):
    if db is None:
        return ""

    docs = db.similarity_search(query, k=3)
    return "\n".join([doc.page_content for doc in docs])