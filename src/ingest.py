import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from metadata_extractor import extract_metadata

DATA_PATH = "data/contracts"
DB_PATH = "vectorstore"

documents = []

for file in os.listdir(DATA_PATH):
    if not file.endswith(".txt"):
        continue

    loader = TextLoader(os.path.join(DATA_PATH, file))
    docs = loader.load()

    for doc in docs:
        doc.metadata.update(extract_metadata(doc.page_content))
        doc.metadata["source"] = file
        documents.append(doc)

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

docs = splitter.split_documents(documents)

embeddings = OllamaEmbeddings(model="llama3")

db = FAISS.from_documents(docs, embeddings)
db.save_local(DB_PATH)

print("✅ Contracts ingested into FAISS")
