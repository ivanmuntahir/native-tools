import fitz
import os

def split_pdf(input_path, start_page, end_page):
    folder_out = "convert-result"
    if not os.path.exists(folder_out): os.makedirs(folder_out)
    
    output_path = os.path.join(folder_out, f"split_{start_page}_to_{end_page}_" + os.path.basename(input_path))
    
    doc = fitz.open(input_path)
    new_doc = fitz.open()
    
    # Indeks halaman di fitz mulai dari 0
    new_doc.insert_pdf(doc, from_page=start_page-1, to_page=end_page-1)
    
    new_doc.save(output_path)
    new_doc.close()
    doc.close()
    return True