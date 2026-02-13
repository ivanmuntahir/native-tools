import pytesseract
from PIL import Image
import fitz  # PyMuPDF
from docx import Document
import os

# Cek lokasi tesseract di Mac (M1/M2/M3 vs Intel)
if os.path.exists('/opt/homebrew/bin/tesseract'):
    pytesseract.pytesseract.tesseract_cmd = r'/opt/homebrew/bin/tesseract'
else:
    pytesseract.pytesseract.tesseract_cmd = r'/usr/local/bin/tesseract'

def ocr_image(image_path):
    try:
        # Menambahkan lang='ind' jika ingin teks Indonesia lebih akurat
        text = pytesseract.image_to_string(Image.open(image_path))
        return text
    except Exception as e:
        print(f"Error OCR gambar: {e}")
        return ""

def convert_to_docx_ocr(input_path, output_folder="convert-result-ocr"):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    filename_base = os.path.basename(input_path).lower().replace(".pdf", "")
    output_docx_path = os.path.join(output_folder, f"{filename_base}_ocr.docx")
    
    document = Document()

    try:
        pdf_document = fitz.open(input_path)
        print(f"Memulai OCR untuk {input_path}...")
        
        for page_num in range(pdf_document.page_count):
            page = pdf_document.load_page(page_num)
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
            
            temp_image_path = f"temp_page_{page_num}.png"
            pix.save(temp_image_path)
            
            ocr_text = ocr_image(temp_image_path)
            
            document.add_heading(f"Halaman {page_num + 1}", level=2)
            document.add_paragraph(ocr_text)
            document.add_page_break()

            if os.path.exists(temp_image_path):
                os.remove(temp_image_path)
            print(f"Halaman {page_num + 1} selesai di-OCR.")

        document.save(output_docx_path)
        return output_docx_path

    except Exception as e:
        print(f"Error konversi OCR: {e}")
        return None