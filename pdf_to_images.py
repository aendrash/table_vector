from pdf2image import convert_from_path, pdfinfo_from_path
from pathlib import Path

# -------- CONFIG --------
PDF_PATH = "data/ISO_14229-1_2013.en.PDF.pdf"
OUTPUT_DIR = Path("output_images")
DPI = 300
IMAGE_FORMAT = "png"

POPPLER_PATH = r"C:\Users\LEGION\Downloads\Release-25.12.0-0\poppler-25.12.0\Library\bin"
# ------------------------

def pdf_to_images():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # 1️⃣ Get total pages ONCE (fast, safe)
    info = pdfinfo_from_path(
        PDF_PATH,
        poppler_path=POPPLER_PATH
    )
    total_pages = int(info["Pages"])
    pad_width = len(str(total_pages))

    print(f"Total pages detected: {total_pages}")

    # 2️⃣ Convert page-by-page till end
    for page_num in range(1, total_pages + 1):
        print(f"Converting page {page_num}/{total_pages}")

        pages = convert_from_path(
            PDF_PATH,
            dpi=DPI,
            first_page=page_num,
            last_page=page_num,
            poppler_path=POPPLER_PATH,
            thread_count=1,          # IMPORTANT for Windows
            use_pdftocairo=True      # IMPORTANT for stability
        )

        page = pages[0]
        output_path = OUTPUT_DIR / f"{page_num:0{pad_width}d}.{IMAGE_FORMAT}"
        page.save(output_path, IMAGE_FORMAT.upper())
        print(f"Saved: {output_path}")

    print("\n All pages converted successfully")

if __name__ == "__main__":
    pdf_to_images()
