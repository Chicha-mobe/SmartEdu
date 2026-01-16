import json
from pathlib import Path

STORAGE_PATH = Path("data/books_storage.json")

def load_books():
    if not STORAGE_PATH.exists():
        return {}
    with open(STORAGE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_books(data: dict):
    with open(STORAGE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def add_book(class_: str, subject: str, author: str, pdf_path: str):
    data = load_books()

    data.setdefault(class_, {})
    data[class_].setdefault(subject, {})
    data[class_][subject][author] = pdf_path

    save_books(data)
