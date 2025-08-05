# pdf_utils.py
import pytesseract
from pdfminer.high_level import extract_text
from PIL import Image
import fitz  # PyMuPDF

def extract_text_from_pdf(path):
    try:
        return extract_text(path)
    except:
        return ""

def extract_text_from_image_pdf(path):
    text = ""
    doc = fitz.open(path)
    for page in doc:
        pix = page.get_pixmap()
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        text += pytesseract.image_to_string(img)
    return text
