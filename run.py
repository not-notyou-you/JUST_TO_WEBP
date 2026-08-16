import os
import sys
from pathlib import Path
from datetime import datetime

try:
    from PIL import Image
except ImportError:
    print("Error: Pillow tidak terinstall. Jalankan: pip install Pillow")
    sys.exit(1)

INPUT_DIR = Path("INPUT")
OUTPUT_DIR = Path("OUTPUT")
REPORT_FILE = Path("report.txt")
QUALITY = 80
METHOD = 6

SUPPORTED_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif",
    ".gif", ".webp", ".ico", ".jfif"
}

def write_report(status, message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{status}] {timestamp} | {message}\n"
    with open(REPORT_FILE, "a", encoding="utf-8") as f:
        f.write(line)

def convert_to_webp(input_path, output_path):
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(input_path) as img:
            if img.mode in ("RGBA", "LA", "P"):
                if img.mode == "P" and "transparency" in img.info:
                    img = img.convert("RGBA")
                else:
                    img = img.convert("RGBA" if img.mode in ("RGBA", "LA") else "RGB")
            elif img.mode != "RGB":
                img = img.convert("RGB")
            img.save(output_path, "WEBP", quality=QUALITY, method=METHOD)
        return True, f"{input_path} -> {output_path}"
    except Exception as e:
        return False, f"{input_path} | Error: {str(e)}"

def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    if REPORT_FILE.exists():
        REPORT_FILE.unlink()
    write_report("INFO", "Proses konversi dimulai")
    write_report("INFO", f"Folder input : {INPUT_DIR.resolve()}")
    write_report("INFO", f"Folder output: {OUTPUT_DIR.resolve()}")
    total_files = 0
    success_count = 0
    failed_count = 0
    skipped_count = 0
    if not INPUT_DIR.exists():
        write_report("ERROR", f"Folder INPUT tidak ditemukan: {INPUT_DIR}")
        print(f"ERROR: Folder INPUT tidak ditemukan. Buat folder INPUT terlebih dahulu.")
        sys.exit(1)
    for input_file in sorted(INPUT_DIR.rglob("*")):
        if not input_file.is_file():
            continue
        total_files += 1
        relative_path = input_file.relative_to(INPUT_DIR)
        if input_file.suffix.lower() not in SUPPORTED_EXTENSIONS:
            skipped_count += 1
            write_report("SKIP", f"{relative_path} | Bukan file gambar yang didukung")
            print(f"SKIP   : {relative_path}")
            continue
        output_file = OUTPUT_DIR / relative_path.with_suffix(".webp")
        success, msg = convert_to_webp(input_file, output_file)
        if success:
            success_count += 1
            write_report("SUCCESS", msg)
            print(f"SUCCESS: {relative_path} -> {output_file.relative_to(OUTPUT_DIR)}")
        else:
            failed_count += 1
            write_report("FAILED", msg)
            print(f"FAILED : {relative_path} | {msg.split('|')[-1].strip()}")
    summary = f"""
========================================
KONVERSI SELESAI
----------------------------------------
Total file ditemukan : {total_files}
Berhasil dikonversi  : {success_count}
Gagal                : {failed_count}
Dilewati (bukan img) : {skipped_count}
----------------------------------------
Laporan tersimpan di : {REPORT_FILE}
========================================
"""
    print(summary)
    write_report("INFO", f"Proses selesai. Berhasil: {success_count}, Gagal: {failed_count}, Dilewati: {skipped_count}")

if __name__ == "__main__":
    main()