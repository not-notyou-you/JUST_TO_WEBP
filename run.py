# run.py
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
    ".jpg", ".jpeg", ".jfif", ".jpe",
    ".png", ".apng",
    ".gif",
    ".bmp", ".dib",
    ".tiff", ".tif",
    ".webp",
    ".ico", ".cur",
    ".avif", ".avifs",
    ".tga", ".icb", ".vda", ".vst",
    ".dds",
    ".pcx", ".dcx",
    ".ppm", ".pbm", ".pgm", ".pfm", ".pnm",
    ".sgi", ".rgb", ".rgba", ".bw",
    ".jp2", ".j2k", ".j2c", ".jpc", ".jpf", ".jpx",
    ".qoi",
    ".icns",
    ".psd",
    ".mpo",
}


def write_report(status, message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(REPORT_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{status}] {timestamp} | {message}\n")


def normalize_mode(img):
    if img.mode == "P":
        if "transparency" in img.info:
            return img.convert("RGBA")
        return img.convert("RGB")
    if img.mode in ("RGBA", "LA", "RGBa"):
        return img.convert("RGBA")
    if img.mode == "1":
        return img.convert("RGB")
    if img.mode not in ("RGB",):
        return img.convert("RGB")
    return img


def convert_to_webp(input_path, output_path):
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(input_path) as img:
            img.load()
            img = normalize_mode(img)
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

    if not INPUT_DIR.exists():
        write_report("ERROR", f"Folder INPUT tidak ditemukan: {INPUT_DIR}")
        print("ERROR: Folder INPUT tidak ditemukan. Buat folder INPUT terlebih dahulu.")
        sys.exit(1)

    total_files = 0
    success_count = 0
    failed_count = 0
    skipped_count = 0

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