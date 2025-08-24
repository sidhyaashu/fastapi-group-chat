from sqlmodel import SQLModel, Field
from datetime import datetime, timezone


class Message(SQLModel,table=True):
    id:int | None = Field(default=None, primary_key=True)
    username: str 
    content: str 
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
