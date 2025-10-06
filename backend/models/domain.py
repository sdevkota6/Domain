from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from bson import ObjectId
import uuid

class BacklinkData(BaseModel):
    domains: int
    total: int

class AgeData(BaseModel):
    years: int
    expiry_date: str

class DomainAnalysis(BaseModel):
    summary: str
    strengths: List[str]
    weaknesses: List[str]
    use_cases: List[str]
    rating: str

class Domain(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    domain: str
    tld: str
    length: int
    snag_score: int
    trust_flow: int
    citation_flow: int
    backlinks: BacklinkData
    age: AgeData
    brandability: int
    categories: List[str]
    analysis: DomainAnalysis
    spam_score: int = 0
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    status: str = "active"

class DomainCreate(BaseModel):
    domain: str

class DomainSearch(BaseModel):
    query: Optional[str] = None
    min_snag_score: Optional[int] = None
    max_snag_score: Optional[int] = None
    tlds: Optional[List[str]] = None
    min_trust_flow: Optional[int] = None
    categories: Optional[List[str]] = None
    page: int = 1
    limit: int = 20