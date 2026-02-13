from PIL import Image
import os

def compress_png(input_path):
    try:
        folder_out = "compress-result"
        if not os.path.exists(folder_out): os.makedirs(folder_out)
        
        filename = os.path.basename(input_path)
        output_path = os.path.join(folder_out, f"kecil_{filename}")
        
        img = Image.open(input_path)
        img_converted = img.convert("P", palette=Image.ADAPTIVE, colors=256)
        img_converted.save(output_path, "PNG", optimize=True)
        
        size_old = os.path.getsize(input_path)
        size_new = os.path.getsize(output_path)
        
        print(f"\n📏 Ukuran Asli: {size_old/1024:.1f} KB")
        print(f"📉 Ukuran Baru: {size_new/1024:.1f} KB")
        
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False