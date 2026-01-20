from src.rag_chat import get_qa_chain, filter_expiring_next_month

qa, db = get_qa_chain()

print("\n📜 Legal Document Chatbot (Deterministic + RAG)")
print("Type 'exit' to quit\n")

while True:
    query = input("Ask: ").lower()
    if query == "exit":
        break

    # 🔥 Deterministic expiry handling
    if "expiring next month" in query:
        docs = filter_expiring_next_month(db)

        if not docs:
            print("\nAnswer:\nNo contracts expiring next month.")
            continue

        print("\nContracts expiring next month:\n")
        for doc in docs:
            print(
                f"- {doc.metadata.get('source')} | "
                f"Expiry: {doc.metadata.get('expiry_date')}"
            )
        continue

    # Default RAG flow
    result = qa.invoke(query)
    print("\nAnswer:\n", result["result"])
