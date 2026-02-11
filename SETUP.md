# Setup Guide

Get your Python tutorial workspace running in under 5 minutes.

---

## Prerequisites

- **Python 3.10+** (check with `python3 --version`)
- **pip** (comes with Python)
- A code editor with Jupyter support (VS Code / Cursor with the Jupyter extension works great)

---

## Quick Start

### 1. Create a virtual environment

```bash
cd /path/to/this/folder
python3 -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Open the first lesson

In VS Code / Cursor, open `lessons/01_python_mindset.ipynb` and select the `.venv` Python kernel.

Click "Run All" or step through cells one at a time.

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `python3: command not found` | Install Python from [python.org](https://python.org) or via `brew install python` |
| Jupyter kernel not showing | Make sure you activated the venv, then run `pip install ipykernel` |
| Import errors in notebooks | Make sure you ran `pip install -r requirements.txt` inside the venv |

---

## Optional: Jupyter in the terminal

If you prefer the classic Jupyter experience:

```bash
pip install jupyter
jupyter notebook
```

Then navigate to the `lessons/` folder in your browser.
