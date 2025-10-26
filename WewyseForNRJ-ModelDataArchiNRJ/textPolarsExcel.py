import polars as pl
from pathlib import Path

file_path = Path("structure_dossiers_eraser/Régie Publicitaire/NEW_AUDIO - MATRICE AUDIO DIGITAL - RD Radio.xlsx").resolve()
print(f"Lecture du fichier : {file_path}")

df = pl.read_excel(file_path)
print(df.head())