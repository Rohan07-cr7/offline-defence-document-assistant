
import pymupdf
import pytesseract
from PIL import Image
import io

from acronym_expander import expand_acronyms

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

doc = pymupdf.open("data/dap_2020.pdf")

total_pages = len(doc)

with open("data/dap_2020.txt", "w", encoding="utf-8") as file:

    for i, page in enumerate(doc):

        text = page.get_text("text")

        # OCR only when normal extraction fails
        if not text.strip():
            pix = page.get_pixmap(
                matrix=pymupdf.Matrix(1.5, 1.5)
            )

            img = Image.open(
                io.BytesIO(pix.tobytes("png"))
            )

            text = pytesseract.image_to_string(
                img, lang="eng"
            )

        # Expand known acronyms
        text = expand_acronyms(text)

        file.write(f"\n--- PAGE {i + 1} ---\n")
        file.write(text + "\n")
        file.flush()

        if (i + 1) % 10 == 0:
            print(f"Processed {i + 1}/{total_pages} pages")

doc.close()

print("PDF extraction and acronym expansion completed!")
