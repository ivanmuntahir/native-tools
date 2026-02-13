import aspose.words as aw
import os

def convert_to_docx_v2(input_path, output_folder="convert-result"):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    filename = os.path.basename(input_path).lower().replace(".pdf", ".docx")
    output_path = os.path.join(output_folder, filename)
    
    try:
        # Aspose secara otomatis menangani layout dengan sangat baik
        doc = aw.Document(input_path)
        doc.save(output_path)
        return output_path
    except Exception as e:
        print(f"Error Aspose: {e}")
        return None