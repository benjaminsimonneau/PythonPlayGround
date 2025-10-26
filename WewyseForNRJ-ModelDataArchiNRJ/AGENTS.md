# Repository Guidelines

## Project Structure & Module Organization
- Root Python scripts drive the NRJ data cartography flow. `CreationDossierCarto.py` materialises the curated parent→child taxonomy and seeds `structure_dossiers_eraser/` for downstream use.
- Profiling jobs emit HTML to `rapports_html/` (pandas) and `rapports_html_polars/` (polars); generated PDFs live alongside those reports, while raw workbooks stay in the mirrored source tree.
- `HTMLtoPDF.py` and `FromHTMLtoPDF4in1.py` depend on Playwright and PyPDF2 for single-page and 4-in-1 exports; keep the `fonts/` directory in place so rendering fallbacks resolve.

## Build, Test, and Development Commands
- `python -m venv .venv && source .venv/bin/activate` to create an isolated Python ≥3.10 environment.
- `pip install -U pandas polars ydata-profiling weasyprint playwright pdf2image reportlab PyPDF2` installs every library referenced by shipped scripts.
- `playwright install chromium` must be run once so HTML→PDF conversions succeed headlessly.
- `python CreationDossierCarto.py`, `python PandasReports.py`, `python PolarReports.py`, and `python FromHTMLtoPDF4in1.py` are the supported entry points; document any new tooling here when you add it.

## Coding Style & Naming Conventions
- Follow PEP 8: four-space indentation, `snake_case` callables, and `UPPER_SNAKE_CASE` configuration constants (`EXTENSIONS`, `DOSSIER_BASE`, etc.).
- Preserve business labels in French literals to match stakeholder vocabulary, but keep identifiers in clear English.
- When extending relation lists or config blocks, group siblings alphabetically and include a short rationale if the hierarchy is not self-evident.

## Testing Guidelines
- No automated harness exists; run profiling scripts on a lightweight sample first and monitor console emoji logs for encoding or sampling warnings.
- Use `PandasReportsOnNewOnly.py` to validate incremental drops before the full scan, and `textPolarsExcel.py` for rapid schema checks.
- After PDF creation, open at least one export per batch and confirm page counts mirror the HTML summary to catch rendering regressions early.

## Commit & Pull Request Guidelines
- Write imperative, scope-limited commits such as `Add Polars summary cards` or `Fix Playwright PDF margins`, avoiding mixed data refreshes.
- Pull requests should summarise intent, list scripts executed with example commands, link any ticket, and specify the dataset snapshot reviewers require.
- Strip confidential workbooks and generated PDFs before pushing (ignore them if new) and describe how to rebuild artefacts locally.

## Security & Data Handling
- Treat everything under `structure_dossiers_eraser/` and derived outputs as confidential; never attach them to PRs or public threads.
- Store credentials in environment variables or ignored `.env` files, and flag required secrets in PR descriptions when relevant.
