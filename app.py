import os
from converters.pdf_to_excel import convert_to_excel
from converters.pdf_to_docx import convert_to_docx
from converters.pdf_to_docx_ocr import convert_to_docx_ocr
from converters.pdf_to_docx_table import convert_to_docx_table
from converters.pdf_compressor import compress_pdf
from converters.compress_img import compress_png 

def main():
    files = [f for f in os.listdir('.') if f.lower().endswith(('.pdf', '.png'))]
    if not files:
        print("\n❌ Gak ada file PDF atau PNG di folder ini, Lur!")
        return
                                            
    print("\n" + "="*40)
    print("      DOC-TOOLS ULTIMATE v1.0 (M4 Pro)")
    print("="*40)

    for i, f in enumerate(files, 1):
        print(f"[{i}] {f}")
    print("[0] Keluar")
    
    try:
        pilihan = input("\nPilih nomor file (misal: 1 atau 1,2): ")
        if pilihan == "0": return

        print("\n--- MAU DIJADIKAN APA? ---")
        print("[1] Word (Layout Standar)")
        print("[2] Word (OCR - Scan)")
        print("[3] Word (TABLE - Struktur)")
        print("[4] Excel (Data Tabel)")
        print("[5] Compress PDF (Kecilkan Size)")
        print("[6] Borongan (Word & Excel)")
        print("[7] Split PDF (Pecah Halaman)")
        print("[8] Kompres Gambar PNG")
        
        aksi = input("Pilih (1-8): ")
        indices = [int(x.strip()) - 1 for x in pilihan.split(',') if x.strip().isdigit()]

        for idx in indices:
            if 0 <= idx < len(files):
                path_in = os.path.abspath(files[idx])
                res = False

                if aksi == "1": res = convert_to_docx(path_in)
                elif aksi == "2": res = convert_to_docx_ocr(path_in)
                elif aksi == "3": res = convert_to_docx_table(path_in)
                elif aksi == "4": res = convert_to_excel(path_in)
                elif aksi == "5": res = compress_pdf(path_in)
                elif aksi == "6":
                    convert_to_docx_table(path_in)
                    res = convert_to_excel(path_in)
                elif aksi == "7":
                    start = int(input("Halaman Mulai: "))
                    end = int(input("Halaman Akhir: "))
                    from converters.pdf_splitter import split_pdf
                    res = split_pdf(path_in, start, end)
                elif aksi == "8":
                    if path_in.lower().endswith('.png'):
                        res = compress_png(path_in)
                    else:
                        print(f"❌ {files[idx]} bukan PNG!")
                
                if res: print(f"✅ Mantap! {files[idx]} Selesai.")
    except Exception as e:
        print(f"❌ Ada masalah: {e}")

if __name__ == "__main__":
    main()