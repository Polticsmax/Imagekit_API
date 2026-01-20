from pydantic import BaseModel, Field
from typing import Optional

class PostUpdate(BaseModel):
    title: str

class PostResponse(BaseModel):
    post_id: int
    title: str
    image_url: Optional[str] = None
    image_id: Optional[str] = None
    user_id: int

    class Config:
        from_attributes = True
