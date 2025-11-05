@echo off
python -m venv .venv
call .venv\\Scripts\\activate
pip install --upgrade pip
pip install -r requirements.txt
uvicorn src.framework.main:app --reload --port 8000

