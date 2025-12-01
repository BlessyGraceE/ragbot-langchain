# File-Based RAG System Guide

## Overview

This system now supports **file-based RAG** with ChromaDB embeddings. You can upload PDF files containing dietary guidelines, which will be:
1. **Extracted** - Text extracted from PDF
2. **Chunked** - Split into smaller pieces for better retrieval
3. **Embedded** - Converted to vector embeddings
4. **Stored** - Saved in ChromaDB for semantic search
5. **Retrieved** - Used for generating personalized recommendations

## Installation

### 1. Install Required Packages

```bash
pip install -r requirements.txt
```

New packages added:
- `pypdf` - PDF text extraction
- `sentence-transformers` - Embedding generation
- `langchain-text-splitters` - Text chunking

### 2. Run Migrations

```bash
python manage.py migrate
```

This adds:
- `pdf_file` field to DietaryGuidelines
- `is_processed` flag
- `chroma_collection_id` for tracking ChromaDB collections

## How It Works

### Traditional RAG Flow (Text Content)
```
Text Input → Database → Keyword Search → LLM
```

### File-Based RAG Flow (PDF Upload)
```
PDF Upload → Extract Text → Chunk → Embed → ChromaDB → Semantic Search → LLM
```

## Usage

### Adding Guidelines with PDF

1. Go to **Guidelines** → **Add Guideline**
2. Fill in:
   - **Title**: e.g., "Diabetic Diet Guidelines"
   - **Category**: e.g., "Diabetes"
   - **PDF File**: Upload your PDF file
   - **Content**: (Optional) Can leave empty if using PDF
3. Click **Add Guideline**

The system will automatically:
- Extract text from PDF
- Split into chunks (1000 chars with 200 overlap)
- Generate embeddings using `all-MiniLM-L6-v2` model
- Store in ChromaDB collection
- Mark as processed

### Generating Recommendations

When you generate recommendations for a client:

1. **Semantic Search**: System queries ChromaDB collections using client's health conditions
2. **Retrieval**: Top relevant chunks are retrieved based on semantic similarity
3. **Augmentation**: Retrieved chunks are added to the prompt
4. **Generation**: LLM generates personalized recommendations

### Processing Status

- **Processed** (Green badge): PDF has been embedded in ChromaDB
- **Not Processed** (Yellow badge): PDF needs processing or processing failed

You can reprocess a PDF by clicking **Reprocess PDF** on the guideline detail page.

## Architecture

### Components

1. **PDFProcessor** (`pdf_processor.py`)
   - Extracts text from PDFs
   - Chunks text into smaller pieces

2. **ChromaService** (`chroma_service.py`)
   - Manages ChromaDB operations
   - Generates embeddings
   - Handles semantic search

3. **DietaryRAGService** (`rag_service.py`)
   - Orchestrates the RAG pipeline
   - Uses ChromaDB for semantic retrieval
   - Falls back to database queries if needed

### Data Flow

```
User uploads PDF
    ↓
PDF saved to media/guidelines/
    ↓
PDFProcessor extracts text
    ↓
Text chunked (1000 chars, 200 overlap)
    ↓
ChromaService generates embeddings
    ↓
Embeddings stored in ChromaDB collection
    ↓
Guideline marked as processed
    ↓
When generating recommendations:
    ↓
Query ChromaDB with client conditions
    ↓
Retrieve top 5 relevant chunks
    ↓
Augment prompt with retrieved context
    ↓
LLM generates personalized recommendations
```

## Configuration

### Settings (`settings.py`)

```python
# ChromaDB
CHROMA_DB_PATH = BASE_DIR / 'chroma_db'

# Embedding Model
EMBEDDING_MODEL_NAME = 'all-MiniLM-L6-v2'  # Fast, good quality

# Chunking
CHUNK_SIZE = 1000      # Characters per chunk
CHUNK_OVERLAP = 200   # Overlap between chunks
```

### Environment Variables

You can override defaults in `.env`:
```
EMBEDDING_MODEL_NAME=all-MiniLM-L6-v2
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
```

## Benefits of File-Based RAG

1. **Semantic Search**: Finds relevant content even without exact keyword matches
2. **Scalability**: Can handle large PDF documents efficiently
3. **Better Context**: Retrieves most relevant chunks, not just category matches
4. **Flexibility**: Works with both PDF uploads and text input

## Troubleshooting

### PDF Not Processing

1. Check file is valid PDF
2. Ensure file is not corrupted
3. Check ChromaDB path is writable
4. Try reprocessing from guideline detail page

### No Results from ChromaDB

- System automatically falls back to database queries
- Check if guideline is marked as "Processed"
- Verify ChromaDB collection exists

### Performance

- First PDF processing may take time (embedding generation)
- Subsequent queries are fast (vector search)
- Consider using GPU for faster embeddings (if available)

## Next Steps

- Add support for other file formats (Word, TXT)
- Implement batch processing for multiple PDFs
- Add embedding model selection
- Implement collection management UI

