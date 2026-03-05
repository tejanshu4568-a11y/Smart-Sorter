import os
import json
import requests
import fitz  # This is PyMuPDF
import docx
import pandas as pd
from pptx import Presentation

def extract_text(file_path):
    """Extracts a small sample of text from various file types."""
    ext = os.path.splitext(file_path)[1].lower()
    text = ""
    
    try:
        if ext == '.pdf':
            doc = fitz.open(file_path)
            for page in doc[:2]: # Only read first 2 pages to be fast
                text += page.get_text() + " "
        elif ext in ['.docx', '.doc']:
            doc = docx.Document(file_path)
            text = " ".join([p.text for p in doc.paragraphs[:10]]) # First 10 paragraphs
        elif ext == '.pptx':
            prs = Presentation(file_path)
            for slide in prs.slides[:2]: # First 2 slides
                for shape in slide.shapes:
                    if hasattr(shape, "text"):
                        text += shape.text + " "
        elif ext == '.csv':
            df = pd.read_csv(file_path, nrows=10) # First 10 rows
            text = df.to_string()
        elif ext == '.txt':
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read(1000) # First 1000 characters
    except Exception as e:
        print(f"Error extracting text from {file_path}: {e}")
        
    return text.strip()

def get_category_from_ai(text):
    """Sends text to local Phi-3 via Ollama and returns a clean category."""
    if not text:
        return "Unreadable"
        
    prompt = f"You are a strict categorization machine. Read the text and output EXACTLY ONE category name (1 to 3 words max). Do not write sentences. Do not explain. Reply ONLY with the category name.\n\nText: {text[:1500]}\n\nCategory:"
    
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "phi3",
        "prompt": prompt,
        "stream": False
    }
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        result = response.json()
        category = result.get('response', '').strip()
        
        # THE CLEANER: Forcibly strip out hallucinations
        category = category.split('\n')[0].strip() # Take only the very first line
        category = category.split('Text:')[0].strip() # Cut off any hallucinated prompt echoes
        category = category.replace('"', '').replace('.', '').strip()
        
        return category
    except requests.exceptions.ConnectionError:
        print("CRITICAL ERROR: Could not connect to Ollama.")
        return "Error"
    except Exception as e:
        print(f"AI Error: {e}")
        return "Error"
if __name__ == "__main__":
    print("--- AI Analyzer Test ---")
    print("Testing connection to local Phi-3 model (this may take a few seconds)...")
    
    test_text = "SQL, Python, and ETL pipelines are essential for managing large datasets and building robust data warehouses."
    print(f"\nSending text: '{test_text}'")
    
    category = get_category_from_ai(test_text)
    
    print(f"\nAI Suggested Category: -> {category} <-")