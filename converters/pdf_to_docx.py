from pdf2docx import Converter
import os

def convert_to_docx(input_path, output_folder="convert-result"):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    filename = os.path.basename(input_path).lower().replace(".pdf", ".docx")
    output_path = os.path.join(output_folder, filename)
    
    try:
        cv = Converter(input_path)
        
        cv.convert(output_path, 
                   start=0, 
                   end=None, 
                   lattice=True, 
                   line_margin=0.2, 
                   word_margin=0.1) 
        
        cv.close()
        return output_path
    except Exception as e:
        print(f"Error detail: {e}")
        return None