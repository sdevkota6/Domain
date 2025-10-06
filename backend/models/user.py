from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime
import uuid

class SubscriptionData(BaseModel):
    plan: str = "free_trial"  # "monthly", "yearly", "free_trial"
    status: str = "active"    # "active", "cancelled", "expired"
    started_at: datetime = Field(default_factory=datetime.utcnow)
    expires_at: Optional[datetime] = None

class ProfileData(BaseModel):
    name: Optional[str] = None
    company: Optional[str] = None

class UsageData(BaseModel):
    searches: int = 0
    alerts: int = 0

class User(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: EmailStr
    password_hash: str
    subscription: SubscriptionData = Field(default_factory=SubscriptionData)
    profile: ProfileData = Field(default_factory=ProfileData)
    usage: UsageData = Field(default_factory=UsageData)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    last_login: Optional[datetime] = None

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    name: Optional[str] = None
    company: Optional[str] = None

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: str
    email: str
    subscription: SubscriptionData
    profile: ProfileData
    usage: UsageData
    created_at: datetime
    last_login: Optional[datetime]