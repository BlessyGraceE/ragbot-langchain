# Django RAG System with Gemini and ChromaDB

A simple yet powerful Retrieval-Augmented Generation (RAG) system built with Django, Google's Gemini AI, and ChromaDB vector database.

## Features

- 📄 **Document Management**: Upload and manage documents
- 🔍 **Semantic Search**: Find relevant information using ChromaDB vector embeddings
- 🤖 **AI-Powered Answers**: Get intelligent responses using Google Gemini AI
- 💾 **Local Storage**: All data stored locally with SQLite and ChromaDB
- 🎨 **Modern UI**: Beautiful, responsive interface built with Bootstrap 5
- 📊 **Query History**: Track all your questions and answers

## Technology Stack

- **Backend**: Django 5.0
- **AI Model**: Google Gemini Pro
- **Vector Database**: ChromaDB
- **Database**: SQLite
- **Frontend**: Bootstrap 5, Bootstrap Icons
- **Embeddings**: Sentence Transformers

## Prerequisites

- Python 3.8 or higher
- Google Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))

## Installation

### 1. Clone or Navigate to the Project

```bash
cd rag
```

### 2. Create a Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_gemini_api_key_here
SECRET_KEY=your-secret-key-here
DEBUG=True
```

**Important**: Replace `your_gemini_api_key_here` with your actual Gemini API key.

### 5. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create a Superuser (Optional)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### 7. Run the Development Server

```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## Usage

### Adding Documents

1. Click on **"Add Document"** in the navigation bar
2. Enter a title and paste your document content
3. Click **"Add Document"** to save
4. The system will automatically:
   - Save the document to the database
   - Split it into chunks
   - Create embeddings
   - Store in ChromaDB

### Asking Questions

1. Go to the home page
2. Type your question in the text area
3. Click **"Ask Question"**
4. The system will:
   - Search for relevant document chunks
   - Use Gemini AI to generate an answer
   - Show you the answer with context

### Managing Documents

- **View All Documents**: Click "Documents" in the navigation
- **View Document Details**: Click on any document title
- **Delete Documents**: Use the delete button on document detail pages

## Project Structure

```
rag/
├── manage.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
├── rag_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── rag_app/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   └── rag_service.py
├── templates/
│   ├── base.html
│   └── rag_app/
│       ├── home.html
│       ├── query_detail.html
│       ├── document_list.html
│       ├── document_form.html
│       ├── document_detail.html
│       └── document_confirm_delete.html
├── chroma_db/          (created automatically)
└── db.sqlite3          (created automatically)
```

## How It Works

### RAG Pipeline

1. **Document Ingestion**:
   - User uploads a document
   - Content is split into chunks (~500 words each)
   - Each chunk is embedded using ChromaDB's default embeddings
   - Embeddings are stored in ChromaDB with metadata

2. **Query Processing**:
   - User asks a question
   - Question is embedded using the same model
   - ChromaDB performs similarity search to find relevant chunks
   - Top 3 most relevant chunks are retrieved

3. **Answer Generation**:
   - Retrieved chunks are combined as context
   - Context + question sent to Gemini AI
   - Gemini generates a contextual answer
   - Answer is displayed to user and saved to history

## Configuration

### Chunk Size

To adjust the chunk size, edit `rag_app/rag_service.py`:

```python
def _split_into_chunks(self, text, chunk_size=500):
    # Adjust chunk_size parameter
```

### Number of Retrieved Documents

To change how many document chunks are retrieved, edit `rag_app/rag_service.py`:

```python
def query(self, question, n_results=3):
    # Adjust n_results parameter
```

### Gemini Model

To use a different Gemini model, edit `rag_app/rag_service.py`:

```python
self.model = genai.GenerativeModel('gemini-pro')
# Change to 'gemini-pro-vision' or other models
```

## Admin Panel

Access the Django admin panel at `http://127.0.0.1:8000/admin/`

Features:
- View all documents and queries
- Search and filter
- Manual data management

## Troubleshooting

### "GEMINI_API_KEY not found"

Make sure you've created a `.env` file with your API key:
```env
GEMINI_API_KEY=your_actual_key_here
```

### ChromaDB Issues

Delete the `chroma_db` folder and restart:
```bash
rm -rf chroma_db  # On Windows: rmdir /s chroma_db
python manage.py runserver
```

### Port Already in Use

Run on a different port:
```bash
python manage.py runserver 8001
```

## Future Enhancements

- [ ] File upload support (PDF, DOCX, TXT)
- [ ] Multiple collection support
- [ ] Advanced search filters
- [ ] Export query history
- [ ] User authentication
- [ ] API endpoints
- [ ] Batch document upload
- [ ] Document versioning

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.

## Acknowledgments

- Google Gemini AI for powerful language models
- ChromaDB for efficient vector storage
- Django for the robust web framework
- Bootstrap for the beautiful UI components

## Support

For questions or issues, please open an issue on the repository.

---

**Happy RAG-ing! 🚀**

