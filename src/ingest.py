import chromadb

client = chromadb.PersistentClient(path="vectordb")

collection = client.get_or_create_collection(
    name="company_docs"
)

collection.add(
    documents=[
        "Company refund policy is 30 days."
    ],
    ids=["doc1"]
)

print("Done")