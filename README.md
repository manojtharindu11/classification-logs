# Classification Logs

Simple log classification project using a hybrid approach:

- Regex rules
- BERT fallback
- LLM for legacy CRM logs

## Project Structure

- `app/` - classification code (`classify.py`, processors)
- `resources/test.csv` - sample input CSV
- `resources/output.csv` - generated output CSV
- `training/training.ipynb` - notebook used for training/experiments
- `script.sh` - simple run script

## Requirements

- Python 3.10+
- Virtual environment recommended

## Setup

```bash
python -m venv .venv
```

### Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Linux / macOS / Git Bash

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

## Environment Variable

If LLM classification is used, create `app/.env` from `app/.env.example` and set:

- `GROQ_API_KEY`

## Run

From project root:

```bash
./script.sh
```

This reads `resources/test.csv` and writes predictions to `resources/output.csv`.

## Direct Run (without script)

```bash
cd app
python classify.py
```
