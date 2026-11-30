# RAG Chatbot for Research Papers

A Retrieval-Augmented Generation (RAG) based chatbot that allows users to interact with research papers and retrieve relevant information using natural language queries.

## Requirements

- **Python:** 3.12
- **LLM Provider:** [Ollama](https://ollama.com/) or any compatible LLM API
- **Python Packages:**
  - `pymupdf` – PDF text extraction
  - `faiss-cpu` – Vector similarity search
  - `numpy` – Numerical computations
  - `pandas` – Data processing
  - `langchain-ollama` – Ollama integration
  - `ragas` – RAG evaluation

## Setup and Installation

### 1. Install Ollama and Download Models

Install [Ollama](https://ollama.com/) and pull the required models:

```bash
ollama pull qwen2.5:7b
ollama pull nomic-embed-text
````

- `qwen2.5:7b` – Language model for generating responses.
- `nomic-embed-text` – Embedding model for converting text into vector representations.

### 2. Set Up the Python Environment

Create a virtual environment:

bash

```bash
python -m venv .venv
```

Activate the environment:

Linux / macOS

bash

```bash
source .venv/bin/activate
```

Windows

bash

```bash
.venv\Scripts\activate
```

Install the required dependencies:

bash

```bash
pip install pymupdf faiss-cpu numpy pandas langchain-ollama ragas
```

### 3. Run the Chatbot

Start the chatbot application:

bash

```bash
python src/chatbot.py
```

## Evaluation

The chatbot's retrieval and response generation performance can be evaluated using [RAGAS](https://docs.ragas.io/).

RAGAS provides metrics to assess the quality of a RAG pipeline, including how effectively relevant context is retrieved and how accurately responses are generated based on that context.

### Run Evaluation

Execute the evaluation script:

```bash
python src/ragas_eval.py
```

## Rebuilding the Knowledge Base

Follow these steps whenever you want to add new research papers or rebuild the knowledge base.

### 1. Add Research Papers

Place your PDF documents inside the following directory:

text

```text
data/pdfs/
```

### 2. Run the Processing Pipeline

Execute the scripts in the following order:

bash

```bash
python src/extract.py
python src/clea.py
python src/chunk.py
python src/embed.py
python src/build_index.py
```

### Pipeline Overview

1. Text Extraction (`extract.py`): Extracts text content from PDF documents.
2. Text Cleaning (`clea.py`): Cleans and preprocesses the extracted text.
3. Text Chunking (`chunk.py`): Splits the processed text into smaller chunks for efficient retrieval.
4. Embedding Generation (`embed.py`): Converts text chunks into vector embeddings.
5. Index Building (`build_index.py`): Creates a FAISS vector index for similarity-based retrieval.

After completing the pipeline, the updated knowledge base is ready to be used by the chatbot.

## How It Works

The application follows a Retrieval-Augmented Generation (RAG) workflow:

1. Research papers are provided as PDF documents.
2. Text is extracted and preprocessed.
3. Extracted text is divided into smaller chunks.
4. Embeddings are generated for each chunk.
5. FAISS indexes the embeddings for efficient similarity search.
6. User queries are converted into embeddings to retrieve relevant document chunks.
7. Retrieved context is passed to the language model to generate relevant responses.