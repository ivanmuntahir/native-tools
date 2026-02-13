import pdfplumber
import pandas as pd
import os

def convert_to_excel(input_path, output_folder="convert-result"):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    filename = os.path.basename(input_path).lower().replace(".pdf", ".xlsx")
    output_path = os.path.join(output_folder, filename)
    
    all_rows = []
    settings = {
        "vertical_strategy": "text",
        "horizontal_strategy": "text",
        "snap_tolerance": 4,
    }

    with pdfplumber.open(input_path) as pdf:
        for i, page in enumerate(pdf.pages):
            table = page.extract_table(table_settings=settings)
            if table:
                for row in table:
                    clean_row = [str(c).replace('\n', ' ').strip() if c else "" for c in row]
                    if any(c != "" for c in clean_row):
                        all_rows.append(clean_row)
    
    if all_rows:
        df = pd.DataFrame(all_rows)
        df.to_excel(output_path, index=False, header=False)
        return output_path
    return None