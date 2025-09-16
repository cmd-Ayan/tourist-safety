# Tourist Safety & Alert System — Backend (Prototype) (With Dataset)

This prototype uses the uploaded `india_danger_zones.json` dataset (polygons) to seed the danger zones table.

Quickstart (VS Code / Replit)
1. Create & activate virtualenv, then install:
   ```bash
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and set API keys (optional).
3. Initialize DB (runs automatically on first start) or run manually:
   ```bash
   python db/init_db.py
   ```
4. Run server:
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   ```

Endpoints:
- GET /health
- POST /update-location  (body: { latitude, longitude, phone? })
- GET /danger-zones
- GET /nearby-places?lat=..&lng=..&type=...
- GET /place-info?lat=..&lng=..

The project is seeded from `india_danger_zones.json` in the project root.


## Frontend Prototype
A minimal `frontend/index.html` is included. Replace `YOUR_GOOGLE_API_KEY` in the file with your Maps API key and open the file in a browser. For best results, serve the file from the backend's static route or a simple static server.
