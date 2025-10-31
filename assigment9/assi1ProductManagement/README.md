1. Create virtualenv and install:
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt

2. Run server:
   uvicorn app.main:app --reload

3. Open docs: http://localhost:8000/docs