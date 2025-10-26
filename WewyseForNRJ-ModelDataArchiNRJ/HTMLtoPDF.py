from playwright.sync_api import sync_playwright
from pathlib import Path
from PyPDF2 import PdfReader

html_files = list(Path(".").rglob("*.html"))
total_pages = 0
total_files = 0

with sync_playwright() as p:
    browser = p.chromium.launch()
    for html_file in html_files:
        pdf_path = html_file.with_suffix(".pdf")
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
        print(f"✅ PDF généré : {pdf_path}")
        total_files += 1

        # Lecture du PDF pour compter ses pages
        try:
            reader = PdfReader(str(pdf_path))
            num_pages = len(reader.pages)
            total_pages += num_pages
            print(f"   → {num_pages} page(s)")
        except Exception as e:
            print(f"   ⚠️ Erreur lors de la lecture de {pdf_path} : {e}")
    browser.close()

print(f"\n📄 Nombre total de PDF générés : {total_files}")
print(f"🧾 Nombre total de pages (tous PDF confondus) : {total_pages}")