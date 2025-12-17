from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from model import predict_spam

app = FastAPI()

# CORS (safe for practice)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

class Message(BaseModel):
    text: str

@app.get("/")
def read_index():
    return FileResponse("static/index.html")

@app.post("/predict")
def predict(msg: Message):
    result = predict_spam(msg.text)
    return {"spam": bool(result)}
