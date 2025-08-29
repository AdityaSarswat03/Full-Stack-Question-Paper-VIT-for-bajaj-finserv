# VIT BFHL API (FastAPI)

**Endpoint:** `POST /bfhl`  
**Status:** returns HTTP 200 on success  
**Identity:**  
- `user_id`: `adityasarswat_17102003`  
- `email`: `adityasarswat17@gmal.com`  
- `roll_number`: `22BCE3002`

## Run locally
```bash
python -m venv .venv
. .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```
Then test:
```bash
curl -X POST http://127.0.0.1:8000/bfhl   -H "Content-Type: application/json"   -d '{"data":["a","1","334","4","R","$"]}'
```

## Deploy (Railway)
1. Create a new project on https://railway.app and link this repo.
2. Set Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`.
3. Deploy and use `POST https://<your-app>.railway.app/bfhl`.

## Deploy (Render)
- Use included `Procfile` or `render.yaml`.
- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

## Example response
```json
{
  "is_success": true,
  "user_id": "adityasarswat_17102003",
  "email": "adityasarswat17@gmal.com",
  "roll_number": "22BCE3002",
  "odd_numbers": ["1"],
  "even_numbers": ["334","4"],
  "alphabets": ["A","R"],
  "special_characters": ["$"],
  "sum": "339",
  "concat_string": "Ra"
}
```
