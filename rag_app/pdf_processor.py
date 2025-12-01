"""
PDF Processing Service
Extracts text from PDF files and chunks it for embedding
"""
import os
from pathlib import Path
from typing import List
from pypdf import PdfReader
from django.conf import settings
from langchain_text_splitters import RecursiveCharacterTextSplitter


class PDFProcessor:
    """Service for processing PDF files"""
    
    def __init__(self):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=getattr(settings, 'CHUNK_SIZE', 1000),
            chunk_overlap=getattr(settings, 'CHUNK_OVERLAP', 200),
            length_function=len,
        )
    
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """
        Extract all text from a PDF file
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            Extracted text as a string
        """
        try:
            reader = PdfReader(pdf_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text.strip()
        except Exception as e:
            raise Exception(f"Error extracting text from PDF: {str(e)}")
    
    def chunk_text(self, text: str) -> List[str]:
        """
        Split text into chunks for embedding
        
        Args:
            text: Text to chunk
            
        Returns:
            List of text chunks
        """
        if not text or not text.strip():
            return []
        
        chunks = self.text_splitter.split_text(text)
        return chunks
    
    def process_pdf(self, pdf_path: str) -> List[str]:
        """
        Complete PDF processing: extract text and chunk it
        
        Args:
            pdf_path: Path to the PDF file
            
        Returns:
            List of text chunks
        """
        # Extract text
        text = self.extract_text_from_pdf(pdf_path)
        
        # Chunk text
        chunks = self.chunk_text(text)
        
        return chunks

