from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
import secrets
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Configuración de CORS
origins = [
    "http://localhost:5173", # La dirección de tu frontend de React
    "http://localhost:5174", # A veces Vite usa otro puerto
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

db = {}

class URL(BaseModel):
    target_url: str

@app.get("/")
def read_root():
    return {"message": "¡Hola, Mentor! El servidor FastAPI está funcionando."}

@app.post("/shorten")
def shorten_url(url: URL):
    target_url = url.target_url
    if not target_url.startswith("http://") and not target_url.startswith("https://"):
        target_url = "http://" + target_url
        
    short_code = secrets.token_urlsafe(6)
    db[short_code] = target_url
    return {"short_url": f"http://localhost:8000/{short_code}"}


# 3. Redirección de URL corta
@app.get("/{short_code}")
def redirect_to_url(short_code: str):
    if short_code in db:
        original_url = db[short_code]
        return RedirectResponse(url=original_url, status_code=302)
    else:
        raise HTTPException(status_code=404, detail="URL no encontrada")