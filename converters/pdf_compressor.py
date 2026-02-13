import fitz
import os

def compress_pdf(input_path):
    folder_out = "convert-result"
    if not os.path.exists(folder_out): os.makedirs(folder_out)
    output_path = os.path.join(folder_out, os.path.basename(input_path).replace(".pdf", "_compressed.pdf"))
    
    doc = fitz.open(input_path)
    
    # Hapus semua font yang tidak terpakai dan metadata yang double
    # Gunakan save() dengan opsi optimasi tertinggi tanpa rasterisasi
    doc.save(
        output_path,
        garbage=4,
        deflate=True,
        clean=True,
        pretty=False,
        linear=False
    )
    
    size_old = os.path.getsize(input_path)
    size_new = os.path.getsize(output_path)
    
    # Logic: Jika hasil kompresi lebih besar dari asli, berarti file sudah mentok optimal
    if size_new >= size_old:
        doc.close()
        # Kita buat duplikat saja agar proses tidak dianggap gagal
        import shutil
        shutil.copy(input_path, output_path)
        print(f"\n💡 Info: File aslimu sudah sangat optimal (limit maksimal).")
    else:
        doc.close()

    print(f"\n📏 Ukuran Asli: {size_old/1024:.1f} KB")
    print(f"📉 Ukuran Baru: {size_new/1024:.1f} KB")
    
    return True