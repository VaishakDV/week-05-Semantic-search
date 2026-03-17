# Week 05 - Semantic Search Engine

A semantic search engine that finds relevant text by meaning,
not keywords. Built with sentence-transformers and ChromaDB.

## What it does
- Converts text into 384-dimensional embedding vectors
- Stores vectors in a local ChromaDB vector database
- Searches by meaning similarity using cosine distance
- Returns ranked results with distance scores
- Finds relevant passages even when exact words don't match

## What I learned
- What embeddings are and how they capture meaning
- How tokenisation differs from embedding
- Cosine similarity and distance scores
- ChromaDB — local vector database setup and querying
- Chunking strategies with overlap
- Why basic RAG returns approximately relevant results
- Why reranking is needed for precise ordering

## How it works
1. Text is split into overlapping chunks of N words
2. Each chunk is converted to a 384-number vector
3. Vectors are stored in ChromaDB with metadata
4. User query is converted to a vector
5. ChromaDB finds chunks with closest vectors
6. Results returned sorted by distance (lower = more relevant)

## Tech Stack
- sentence-transformers (free, local embeddings)
- ChromaDB (free, local vector database)
- all-MiniLM-L6-v2 embedding model (384 dimensions)

## How to run
1. Clone the repo
2. Create virtual environment and activate it
3. pip install chromadb sentence-transformers anthropic python-dotenv
4. python main.py
