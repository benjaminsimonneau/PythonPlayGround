from pathlib import Path
from playwright.sync_api import sync_playwright
from PyPDF2 import PdfReader
from pdf2image import convert_from_path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import tempfile
import os

# === CONFIGURATION ===
HTML_ROOT_DIR = Path(".").resolve()
PDF_SUFFIX = ".pdf"
PDF_4IN1_SUFFIX = "_4in1.pdf"
margin_x = 5  # en points 
margin_y = 5  # en points

# Dimensions A4 portrait
page_width, page_height = A4

def generate_pdf_from_html(html_file: Path) -> Path:
    """Convertit un fichier HTML en PDF via Playwright."""
    pdf_path = html_file.with_suffix(PDF_SUFFIX)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(f"file://{html_file.resolve()}")
        page.pdf(
            path=str(pdf_path),
            format="A4",
            landscape=True,
            display_header_footer=False,
            print_background=True
        )
        page.close()
        browser.close()
    return pdf_path

def create_pdf_4in1(images, output_pdf_path):
    """Crée un PDF avec 4 pages par feuille A4 en mode portrait."""
    c = canvas.Canvas(str(output_pdf_path), pagesize=A4)
    img_width = (page_width / 2) - 2 * margin_x
    img_height = (page_height / 2) * 0.7 - 2 * margin_y   # Ajustement pour marges

    for i in range(0, len(images), 4):
        batch = images[i:i+4]
        for idx, img in enumerate(batch):
            x = (idx % 2) * (page_width / 2) + margin_x
            y = page_height - ((idx // 2 + 1) * (page_height / 2)) + margin_y
            img_path = os.path.join(tempfile.gettempdir(), f"page_{i+idx}.jpg")
            img.save(img_path, "JPEG")
            c.drawImage(img_path, x, y, width=img_width, height=img_height)
            os.remove(img_path)
        c.showPage()
    c.save()

# === SCRIPT PRINCIPAL ===
html_files = list(HTML_ROOT_DIR.rglob("*.html"))
total_html_pages = 0
total_html_files = 0
total_final_pages = 0

for html_file in html_files:
    print(f"\n🧩 Traitement : {html_file.relative_to(HTML_ROOT_DIR)}")

    # Étape 1 : HTML → PDF
    try:
        pdf_path = generate_pdf_from_html(html_file)
        print(f"✅ PDF généré : {pdf_path}")
        total_html_files += 1

        reader = PdfReader(str(pdf_path))
        num_pages = len(reader.pages)
        total_html_pages += num_pages
        print(f"   → {num_pages} page(s)")
    except Exception as e:
        print(f"   ❌ Erreur Playwright : {e}")
        continue

    # Étape 2 : PDF → 4-en-1 PDF
    try:
        images = convert_from_path(str(pdf_path), dpi=150)
        output_path = pdf_path.with_name(pdf_path.stem + PDF_4IN1_SUFFIX)
        create_pdf_4in1(images, output_path)
        print(f"📄 PDF compressé (4-en-1) : {output_path.name} ({len(images)} pages source)")
        total_final_pages += (len(images) + 3) // 4
    except Exception as e:
        print(f"   ❌ Erreur compression 4-en-1 : {e}")

# === RÉCAPITULATIF ===
print("\n✅ Terminé")
print(f"🔢 Nombre total de rapports HTML : {total_html_files}")
print(f"🧾 Nombre total de pages PDF : {total_html_pages}")
print(f"📄 Nombre total de pages finales (4-en-1) : {total_final_pages}")