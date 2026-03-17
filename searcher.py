import chromadb
from embedder import Embedder


class Searcher:
    def __init__(self, collection_name="books"):
        self.embedder = Embedder()
        self.client = chromadb.Client()
        self.collection = self.client.create_collection(
            name=collection_name,
            get_or_create=True
        )

    def add_chunks(self, chunks, source="unknown"):
        for i, chunk in enumerate(chunks):
            embedding = self.embedder.embed(chunk)
            self.collection.add(
                ids=[f"{source}_{i}"],
                embeddings=[embedding],
                documents=[chunk],
                metadatas=[{"source": source, "chunk_id": i}]
            )
        print(f"Added {len(chunks)} chunks from '{source}'")

    def search(self, query, n_results=3):
        query_embedding = self.embedder.embed(query)

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )

        matches = []
        for i, doc in enumerate(results["documents"][0]):
            matches.append({
                "text": doc,
                "source": results["metadatas"][0][i]["source"],
                "chunk_id": results["metadatas"][0][i]["chunk_id"],
                "distance": results["distances"][0][i]
            })

        return matches