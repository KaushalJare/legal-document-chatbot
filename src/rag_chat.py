from langchain.chains import RetrievalQA
from langchain_community.llms import Ollama
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.prompts import PromptTemplate

from src.prompts import LEGAL_QA_PROMPT
from src.date_filters import is_expiring_next_month

DB_PATH = "vectorstore"


def get_qa_chain():
    embeddings = OllamaEmbeddings(model="llama3")

    db = FAISS.load_local(
        DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    llm = Ollama(
        model="llama3",
        temperature=0
    )

    prompt = PromptTemplate(
        input_variables=["context", "question"],
        template=LEGAL_QA_PROMPT
    )

    qa = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=db.as_retriever(search_kwargs={"k": 20}),
        chain_type_kwargs={"prompt": prompt},
        return_source_documents=True
    )

    return qa, db


def filter_expiring_next_month(db):
    docs = db.similarity_search("", k=100)

    results = []
    for doc in docs:
        expiry = doc.metadata.get("expiry_date")
        if is_expiring_next_month(expiry):
            results.append(doc)

    return results
