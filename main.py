from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from routes import location, danger, places
import os
from db import init_db

app = FastAPI(title="Tourist Safety Backend (Prototype) - With Dataset")

# ✅ Serve frontend folder as static files
FRONTEND_DIR = os.path.join(os.path.dirname(__file__), "frontend")
if os.path.exists(FRONTEND_DIR):
    app.mount("/frontend", StaticFiles(directory=FRONTEND_DIR), name="frontend")

# ✅ Make "/" load index.html
@app.get("/")
async def serve_frontend():
    index_file = os.path.join(FRONTEND_DIR, "index.html")
    if os.path.exists(index_file):
        return FileResponse(index_file)
    return {"message": "Frontend not found. Please check the 'frontend' folder."}

# Routers
app.include_router(location.router, tags=["location"])
app.include_router(danger.router, tags=["danger"])
app.include_router(places.router, tags=["places"])

@app.on_event("startup")
def startup_event():
    db_path = os.path.join(os.path.dirname(__file__), "data", "safety.db")
    if not os.path.exists(db_path):
        init_db.create_and_seed_db(db_path)
    print("Startup complete. DB ready at", db_path)

@app.get("/health")
def health():
    return {"status": "ok", "app": "tourist-safety-backend-prototype"}
