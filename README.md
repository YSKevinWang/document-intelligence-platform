### Intelligent Document Platform

A personal project for searching and asking questions about PDFs using semantic search and RAG.

I started this project because I wanted to understand how document Q&A systems actually work instead of just connecting a PDF to an LLM and calling it done.

The project is still in progress, but the main pipeline is already working :)

## What it can do

Right now, the project can:

Load PDF and .txt files
Extract text while keeping page numbers and filenames
Clean messy extracted text
Split documents into overlapping chunks
Save processed chunks to JSON
Search documents using TF-IDF
Search documents using embeddings and semantic similarity
Rank the most relevant chunks for a query
Evaluate retrieval using Recall@K, MRR, and latency
Generate embeddings using all-MiniLM-L6-v2

I also tested different chunk sizes and overlap values to see how they affect retrieval.


## Tech used
Python
PyMuPDF
scikit-learn
NumPy
sentence-transformers
TF-IDF
cosine similarity
OpenAI API
Git

## Running the project

Create a virtual environment:

python -m venv venv

Activate it on Windows:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

Put a PDF inside:

data/raw/

Process it:

python src/process_document.py

Generate embeddings:

python src/generate_embeddings.py

Run semantic search:

python src/semantic_search.py


## What is left

The main things I still want to finish are:

Complete the RAG pipeline
Connect the project to an LLM
Show citations with answers
Add confidence thresholds
Refuse to answer when the retrieved evidence is weak
Test answerable and unanswerable questions
Build a simple user interface
Add more automated tests
Improve the project structure as it gets larger

Later, I also want to experiment with features such as:

hybrid keyword + semantic search
better chunking strategies
reranking
document comparison
contradiction detection
checking whether generated answers are actually supported by their citations
