# AI/ML Course Planning Assistant (RAG-Based)

##  Overview
This project implements a **Retrieval-Augmented Generation (RAG)** based assistant designed to help students with academic course planning using catalog data.

The assistant is capable of:
- Checking course prerequisites with reasoning
- Generating course plans for upcoming terms
- Answering program requirement queries
- Asking clarifying questions when inputs are missing
- Safely abstaining when information is not available in the catalog

All responses are strictly grounded in the provided documents with **citations and structured output**.

---

##  Features

-  Prerequisite eligibility checking (Eligible / Not Eligible / Need More Info)
-  Multi-step prerequisite reasoning (A → B → C)
-  Course plan generation with justification
-  Clarifying questions for incomplete inputs
-  Safe abstention for out-of-scope queries
-  Evaluation with performance metrics

---

##  Architecture

Pipeline:

Documents → Chunking → Embeddings → Vector Store (ChromaDB) → Retriever → LLM → Structured Output

- **Embedding Model**: all-MiniLM-L6-v2  
- **Vector Database**: ChromaDB  
- **Approach**: Retrieval-Augmented Generation (RAG)

---

##  Implementation Details

###  Data
- Course descriptions (20+)
- Program requirement documents
- Academic policy documents

###  Processing Steps
1. Document ingestion
2. Text cleaning and chunking
3. Embedding generation
4. Storage in Chroma vector database
5. Retrieval based on user query
6. LLM-based response generation
