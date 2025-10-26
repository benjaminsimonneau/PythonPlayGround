import os
import polars as pl
from pathlib import Path
from datetime import datetime
import time
start_time = time.time()

# Paramètres
DOSSIER_BASE = "structure_dossiers_eraser"
DOSSIER_RAPPORTS = "rapports_html_polars"
EXTENSIONS = [".csv", ".xlsx", ".xls"]
PREFIX = "OUT_"

# Création du dossier de sortie
os.makedirs(DOSSIER_RAPPORTS, exist_ok=True)

def is_valid_file(file: Path):
    return file.suffix.lower() in EXTENSIONS and not file.name.startswith(PREFIX)

def read_dataset(filepath: Path) -> pl.DataFrame | None:
    try:
        if filepath.suffix.lower() == ".csv":
            return pl.read_csv(filepath)
        elif filepath.suffix.lower() in [".xlsx", ".xls"]:
            return pl.read_excel(filepath)
    except Exception as e:
        print(f"❌ Erreur lecture {filepath} : {e}")
        return None

def generate_html_report(df: pl.DataFrame, filepath: Path, output_path: Path):
    try:
        basic_info = f"""
        <h1>Profiling : {filepath.name}</h1>
        <p><strong>Lignes :</strong> {df.height} — <strong>Colonnes :</strong> {df.width}</p>
        <p><strong>Colonnes :</strong></p>
        <ul>
        {''.join(f"<li>{col} ({df[col].dtype})</li>" for col in df.columns)}
        </ul>
        """

        null_info = df.null_count().transpose(include_header=True)
        null_html = null_info.to_frame().write_html()

        stats_html = df.describe().write_html()

        with open(output_path, "w", encoding="utf-8") as f:
            f.write("<html><body>")
            f.write(basic_info)
            f.write("<h2>Valeurs nulles</h2>")
            f.write(null_html)
            f.write("<h2>Statistiques descriptives</h2>")
            f.write(stats_html)
            f.write("</body></html>")

        print(f"✅ Rapport HTML généré : {output_path.name}")

    except Exception as e:
        print(f"❌ Erreur génération rapport {filepath} : {e}")

def scan_and_analyze(root_dir: str, output_dir: str):
    total_files = 0
    total_errors = 0
    start_time = datetime.now()

    for path in Path(root_dir).rglob("*"):
        if path.is_file() and is_valid_file(path):
            print(f"🔍 Lecture : {path}")
            df = read_dataset(path)
            if df is None:
                total_errors += 1
                continue

            output_name = path.stem + "_report_polars.html"
            output_path = Path(output_dir) / output_name
            generate_html_report(df, path, output_path)
            total_files += 1

    duration = datetime.now() - start_time
    print(f"\n📊 Fichiers traités : {total_files}")
    print(f"⚠️ Fichiers en erreur : {total_errors}")
    print(f"⏱️ Durée totale : {duration}")

if __name__ == "__main__":
    scan_and_analyze(DOSSIER_BASE, DOSSIER_RAPPORTS)