# Quick Setup Guide

Follow these steps to get your RAG system up and running in 5 minutes!

## Step 1: Get Your Gemini API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key

## Step 2: Set Up the Project

Open your terminal/command prompt and navigate to the project folder:

```bash
cd C:\Users\bless\OneDrive\Desktop\rag
```

## Step 3: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

## Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Django
- Google Generative AI (Gemini)
- ChromaDB
- Sentence Transformers
- Python-dotenv

## Step 5: Create Environment File

Create a file named `.env` in the project root with this content:

```env
GEMINI_API_KEY=paste_your_api_key_here
SECRET_KEY=django-insecure-your-secret-key-12345
DEBUG=True
```

**Replace `paste_your_api_key_here` with your actual Gemini API key from Step 1!**

## Step 6: Initialize the Database

```bash
python manage.py makemigrations
python manage.py migrate
```

## Step 7: (Optional) Create Admin User

```bash
python manage.py createsuperuser
```

Enter your desired username, email, and password.

## Step 8: Start the Server

```bash
python manage.py runserver
```

## Step 9: Open Your Browser

Go to: **http://127.0.0.1:8000/**

You should see the RAG System homepage! 🎉

## Quick Test

1. **Add a Document:**
   - Click "Add Document"
   - Title: "Python Basics"
   - Content: "Python is a high-level programming language. It was created by Guido van Rossum and first released in 1991. Python is known for its simple syntax and readability."
   - Click "Add Document"

2. **Ask a Question:**
   - Go back to home
   - Ask: "Who created Python?"
   - Click "Ask Question"
   - You should get an AI-generated answer!

## Troubleshooting

**Problem: "ModuleNotFoundError"**
- Solution: Make sure virtual environment is activated and you ran `pip install -r requirements.txt`

**Problem: "GEMINI_API_KEY not set"**
- Solution: Check that your `.env` file exists and has the correct API key

**Problem: "Port 8000 already in use"**
- Solution: Run on different port: `python manage.py runserver 8001`

**Problem: ChromaDB errors**
- Solution: Delete `chroma_db` folder and restart

## Next Steps

- Add more documents to build your knowledge base
- Experiment with different questions
- Check out the admin panel at `/admin`
- Read the full README.md for advanced configuration

## Need Help?

- Check the README.md for detailed documentation
- Review Django logs in the terminal
- Make sure your Gemini API key is valid

---

**Enjoy your RAG system! 🚀**

