from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from app.services.websoket import manager
from app.db.session import init_db,engine
from app.db.models import Message
from sqlmodel import Session, select
from contextlib import asynccontextmanager
from app.core.config import settings



@asynccontextmanager
async def lifespan(app: FastAPI):
    print("DB Connection Open")
    init_db()
    yield
    print("DB Connection Closed")


app = FastAPI(lifespan=lifespan,title=settings.APP_NAME,version=settings.APP_VERSION)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.websocket("/ws/chat")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()

            with Session(engine) as session:
                msg = Message(username="Anonymous", content=data)
                session.add(msg)
                session.commit()

            await manager.broadcast(data)
    except WebSocketDisconnect:
        manager.disconnect(websocket)