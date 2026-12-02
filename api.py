from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from database import Database

app = FastAPI()
db = Database(os.getenv("MONGO_URL"))
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.get("/api/user/{user_id}")
async def get_user(user_id: int):
    return await db.get_user(user_id)

@app.get("/api/commands")
async def get_commands():
    return [
        {"name":"profile","cmd":"!profile","alias":"!p"},
        {"name":"daily","cmd":"!daily","amount":"50K-125K"},
        {"name":"balance","cmd":"!balance"},
    ]

# شغل بـ: uvicorn api:app --host 0.0.0.0 --port 8000