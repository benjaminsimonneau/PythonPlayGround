import os
import pandas as pd
from ydata_profiling import ProfileReport
import time
start_time = time.time()

# === Paramètres ===
dossier_base = "structure_dossiers_eraser"
dossier_rapports = "rapports_html"
max_file_size_mb = 10  # Seuil à partir duquel on applique minimal=True
echantillonnage_n = 10000  # échantillonner les très gros fichiers


def is_supported_file(file):
    return file.lower().endswith((".xlsx", ".xls", ".csv")) and not file.startswith("OUT_")


def read_file(filepath):
    try:
        if filepath.endswith(".csv"):
            try:
                return pd.read_csv(filepath, encoding="utf-8")
            except UnicodeDecodeError:
                return pd.read_csv(filepath, encoding="ISO-8859-1")
        elif filepath.endswith(".xlsx"):
            return pd.read_excel(filepath, engine="openpyxl")
        elif filepath.endswith(".xls"):
            return pd.read_excel(filepath, engine="xlrd")
    except Exception as e:
        print(f"❌ Erreur lecture {filepath} → {e}")
        return None


def analyze_and_export(filepath, output_dir):
    df = read_file(filepath)
    if df is None:
        return

    file_size_mb = os.path.getsize(filepath) / (1024 * 1024)
    use_minimal = file_size_mb > max_file_size_mb
    filename = os.path.basename(filepath)

    print(f"📊 Analyse de {filename} ({file_size_mb:.1f} Mo) → minimal={use_minimal}")

    # échantillonnage optionnel pour les très gros fichiers
    if df.shape[0] > echantillonnage_n * 2:
        df = df.sample(n=echantillonnage_n, random_state=42)
        print(f"⚠️  Fichier échantillonné à {echantillonnage_n} lignes")

    try:
        profile = ProfileReport(
            df,
            title=f"Profiling : {filename}",
            explorative=True,
            minimal=use_minimal
        )
        output_path = os.path.join(output_dir, f"{os.path.splitext(filename)[0]}_report.html")
        profile.to_file(output_path)
        print(f"✅ Rapport HTML : {output_path}")
    except Exception as e:
        print(f"❌ Erreur analyse {filepath} → {e}")


def scan_and_process_folders(root_dir, output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    for foldername, _, files in os.walk(root_dir):
        data_files = [f for f in files if is_supported_file(f)]
        for file in data_files:
            full_path = os.path.join(foldername, file)
            analyze_and_export(full_path, output_dir)


if __name__ == "__main__":
    print("🔍 Scan des fichiers de données...")
    scan_and_process_folders(dossier_base, dossier_rapports)
    print("📁 Tous les rapports HTML sont disponibles dans :", dossier_rapports)

end_time = time.time()
elapsed_time = end_time - start_time
print(f"⏱️ Temps total de traitement : {elapsed_time:.2f} secondes")