# VitaReport

FastAPI boilerplate (MVC).

## Layout

```
app/
  models/         # Model
  views/          # View (routes)
  controllers/    # Controller
  core/           # settings
  main.py
```

## Setup

```bash
cd VitaReport
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

- Health: `GET http://127.0.0.1:8000/health`
- Docs: `http://127.0.0.1:8000/docs`
