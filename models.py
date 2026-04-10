from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class TodoCreate(BaseModel):
    """Schema for creating a todo (POST request)"""
    id: int
    title: str
    description: Optional[str] = None
    day: Optional[str] = None


class TodoResponse(BaseModel):
    """Schema for todo responses (GET request)"""
    id: int
    title: str
    created_at: datetime
    description: Optional[str] = None
    day: Optional[str] = None

    class Config:
        from_attributes = True
