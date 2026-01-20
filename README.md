# 🏛️ Legal Document Chatbot (Open-Source LLM + RAG)

An **AI-powered legal document analysis chatbot** that combines **Retrieval-Augmented Generation (RAG)** with **deterministic Python logic** to answer compliance-critical legal questions accurately.

This system enables querying contracts using **natural language**, while avoiding hallucinations for date-based and rule-based queries.

---

## 🚀 Key Features

✅ Natural language querying of legal contracts
✅ **Exact expiry-date filtering using Python (no LLM guessing)**
✅ Clause detection (indemnity, termination notice)
✅ Retrieval-Augmented Generation (FAISS + LLM)
✅ Open-source LLM (**Ollama – LLaMA 3**)
✅ Fully offline & free (no paid APIs)
✅ Production-grade architecture

---

## 🧠 Example Queries

```text
Which contracts lack indemnity clause?
Show all contracts expiring next month
List contracts with termination period less than 30 days
Summarize this contract
```

---

## 🧱 Architecture Overview

```
Legal Contracts (TXT/PDF)
        ↓
Metadata Extraction (expiry, clauses, termination)
        ↓
Vector Embeddings (Ollama)
        ↓
FAISS Vector Store
        ↓
Query Router
 ├── Deterministic Python Filters (Dates, Rules)
 └── LLM + RAG (Semantic Legal Q&A)
        ↓
Final Answer
```

---

## 📁 Project Structure

```
legal-document-chatbot/
│
├── data/
│   └── contracts/
│       ├── contract1.txt
│       ├── contract2.txt
│
├── vectorstore/                # FAISS index (auto-generated)
│
├── src/
│   ├── __init__.py
│   ├── ingest.py               # Document ingestion & vector creation
│   ├── metadata_extractor.py   # Legal metadata extraction
│   ├── date_filters.py         # Deterministic expiry logic
│   ├── rag_chat.py             # RAG + FAISS pipeline
│   └── prompts.py              # Legal prompt templates
│
├── app.py                      # Main application
├── requirements.txt
└── README.md
```

---

## ⚙️ Technology Stack

| Component            | Technology           |
| -------------------- | -------------------- |
| Programming Language | Python 3.10          |
| LLM                  | LLaMA-3 (via Ollama) |
| Vector Database      | FAISS                |
| Framework            | LangChain            |
| Embeddings           | Ollama Embeddings    |
| Date Parsing         | dateparser           |
| Environment          | Conda / Virtualenv   |

---

## 🧪 Why Deterministic Logic Matters

For legal and compliance applications, **LLM hallucinations are unacceptable**.

This project:

* Uses **Python logic** for expiry-date queries
* Uses **LLM only for semantic understanding**
* Separates **business rules from language generation**

> ✔ Enterprise-grade design
> ✔ Audit-safe answers
> ✔ Interview-ready explanation

---

## 🖥️ Setup Instructions (Windows / Linux / macOS)

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/legal-document-chatbot.git
cd legal-document-chatbot
```

---

### 2️⃣ Create Conda Environment

```bash
conda create -n legal_rag python=3.10 -y
conda activate legal_rag
```

---

### 3️⃣ Install Dependencies

⚠️ **Important:** PowerShell requires single-line commands.

```powershell
pip install langchain==0.2.16 langchain-community==0.2.16 langchain-core==0.2.40 langchain-text-splitters faiss-cpu "numpy<2.0" dateparser tqdm
```

---

### 4️⃣ Install Ollama (Open-Source LLM)

Download and install from:
👉 [https://ollama.com/download](https://ollama.com/download)

Pull the model:

```bash
ollama pull llama3
```

Verify:

```bash
ollama run llama3
```

---

### 5️⃣ Add Contract Files

Place legal contracts inside:

```
data/contracts/
```

Supported formats:

* `.txt` (default)
* `.pdf` (can be added easily)

---

### 6️⃣ Ingest Contracts into FAISS

```bash
python src/ingest.py
```

Expected output:

```
✅ Contracts ingested into FAISS
```

---

### 7️⃣ Run the Chatbot

```bash
python app.py
```

---

## 🧪 Sample Interaction

```text
📜 Legal Document Chatbot (Deterministic + RAG)

Ask: Which contracts lack indemnity clause?

Answer:
ContractA.txt does not contain an indemnity clause.
```

```text
Ask: Show all contracts expiring next month

Contracts expiring next month:
- contract1.txt | Expiry: 2025-03-31
```

---

## 🔐 Deterministic Expiry Filtering (Key Design)

Expiry-based queries are handled using **Python date logic**:

* No LLM guessing
* No hallucinations
* Exact results

This makes the system suitable for:

* Legal teams
* Compliance auditing
* Contract lifecycle management

---

## ⚠️ Important Notes

### FAISS Re-ingestion Required

If you change:

* LangChain version
* Pydantic version

You must delete:

```
vectorstore/
```

and re-run:

```bash
python src/ingest.py
```

FAISS pickle files are **not version-stable**.

---

## 🚀 Future Enhancements

* 🔹 Streamlit Web UI
* 🔹 PDF ingestion
* 🔹 Clause-level highlighting
* 🔹 Contract risk scoring
* 🔹 Docker deployment
* 🔹 Role-based access
* 🔹 Multi-LLM switching

---

## 👨‍💻 Author

**Kaushal Jare**
AI / ML Engineer
GitHub: [https://github.com/KaushalJare](https://github.com/KaushalJare)

---

## ⭐ If You Like This Project

Please ⭐ the repository — it helps others discover it!

---

## 📜 License

MIT License
Free for academic and commercial use.
