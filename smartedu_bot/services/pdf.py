import pdfplumber

def get_page_text(pdf_path: str, page_number: int) -> str:
    with pdfplumber.open(pdf_path) as pdf:
        if page_number < 1 or page_number > len(pdf.pages):
            return "Страница вне диапазона."
        return pdf.pages[page_number - 1].extract_text() or "Текст не найден."
