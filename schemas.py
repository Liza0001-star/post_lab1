from pydantic import BaseModel
from typing import Optional
from datetime import date

class TodoCreate(BaseModel):
    title: str

class TodoResponse(BaseModel):
    id: int
    title: str

    class Config:
        from_attributes = True

