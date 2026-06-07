import chromadb

client = chromadb.PersistantClient(path = "chroma_db")

collection = client.get_or_create_collection(name="medical_reports")

def store_chunks(chunks, embeddings):
    ids = []
    
    for i in range(len(chunks)):
        ids.append(str(i))

        collection.add(
            ids=ids,
            documents=chunks,
            embeddings=embeddings.toloist()
        )