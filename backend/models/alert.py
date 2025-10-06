from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import uuid

class AlertCriteria(BaseModel):
    min_snag_score: Optional[int] = None
    max_snag_score: Optional[int] = None
    tlds: Optional[List[str]] = None
    keywords: Optional[List[str]] = None
    min_trust_flow: Optional[int] = None
    categories: Optional[List[str]] = None

class Alert(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    name: str
    criteria: AlertCriteria
    is_active: bool = True
    matches_count: int = 0
    last_match: Optional[datetime] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class AlertCreate(BaseModel):
    name: str
    criteria: AlertCriteria

class AlertUpdate(BaseModel):
    name: Optional[str] = None
    criteria: Optional[AlertCriteria] = None
    is_active: Optional[bool] = None