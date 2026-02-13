import pdfplumber
from docx import Document
from docx.enum.section import WD_ORIENT
import os

def convert_to_docx_table(input_path, output_folder="convert-result-skp"):
    if not os.path.exists(output_folder): os.makedirs(output_folder)
    
    output_path = os.path.join(output_folder, os.path.basename(input_path).replace(".pdf", "_skp.docx"))
    doc = Document()

    with pdfplumber.open(input_path) as pdf:
        for page in pdf.pages:
            # Gunakan 'join_tolerance' dan 'edge_min_length' untuk deteksi garis tipis
            table_settings = {
                "vertical_strategy": "lines", 
                "horizontal_strategy": "lines",
                "snap_tolerance": 3,
                "join_tolerance": 3,
            }
            
            tables = page.extract_tables(table_settings)
            
            for table in tables:
                rows = len(table)
                cols = len(table[0])
                docx_table = doc.add_table(rows=rows, cols=cols)
                docx_table.style = 'Table Grid'
                
                for r_idx, row in enumerate(table):
                    for c_idx, cell in enumerate(row):
                        if cell:
                            # Bersihkan teks dari enter berlebih agar layout gak melar
                            clean_text = str(cell).replace('\n', ' ').strip()
                            docx_table.cell(r_idx, c_idx).text = clean_text

    doc.save(output_path)
    return output_path