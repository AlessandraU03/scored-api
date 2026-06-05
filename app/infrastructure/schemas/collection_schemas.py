from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class CollectionCreateRequest(BaseModel):
    name: str
    description: Optional[str] = None
    cover_color: str = "#1a1a2e"

class CollectionUpdateRequest(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    cover_color: Optional[str] = None

class CollectionTitleRequest(BaseModel):
    title_id: int

class CollectionResponse(BaseModel):
    id: int
    user_id: int
    name: str
    description: Optional[str] = None
    cover_color: str
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}
