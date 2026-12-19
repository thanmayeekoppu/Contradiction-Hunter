# Contradiction Hunter — FOR07

**AI-powered Cross-Statement Fact Checker**

A beginner-friendly Streamlit prototype that demonstrates source-aware comparison of fictional statements.

## Current prototype scope
- Multiple editable statement inputs.
- Conservative extraction of explicit clock times.
- Approximate time phrases are marked uncertain and excluded from automatic mismatch flags.
- Side-by-side original excerpts for potential time mismatches.
- Simple event-time table and JSON export.
- Unit tests for explicit and approximate time handling.

## Important limitations
This is an early prototype, not a finished AI forensic system. It currently compares explicit clock times only. It does **not** implement date, location, quantity, event-sequence, PDF ingestion, semantic interpretation, authentication, audit logging, or a reviewer override workflow. It uses no LLM API yet. Do not describe unimplemented safeguards or capabilities as working features.

All included case material is fictional. Use only fictional or authorized non-sensitive data. A mismatch is a review signal, not proof of wrongdoing.

## Run on Windows
1. Install Python 3 and make sure `Add python.exe to PATH` is selected.
2. Open this folder in VS Code.
3. In the VS Code terminal, create an environment:

   `py -m venv .venv`

4. Activate it in PowerShell:

   `.\.venv\Scripts\Activate.ps1`

5. Install dependencies:

   `python -m pip install -r requirements.txt`

6. Start the app:

   `python -m streamlit run app.py`

## Run tests
`python -m pytest`

## Suggested next development steps
1. Improve extraction and preserve exact source spans.
2. Add date, location and quantity facts with conservative normalization.
3. Add PDF/TXT upload and page/source references.
4. Add reviewer decisions and an audit trail.
5. Build a labeled fictional test set and report measured results honestly.
