from fastapi import APIRouter, Depends, HTTPException
from typing import List
from services.alert_service import AlertService
from models.alert import Alert, AlertCreate, AlertUpdate
from models.user import UserResponse
from motor.motor_asyncio import AsyncIOMotorDatabase
from database import get_database
from routes.auth_routes import get_current_user

router = APIRouter(prefix="/api/alerts", tags=["alerts"])

def get_alert_service(db: AsyncIOMotorDatabase = Depends(get_database)) -> AlertService:
    return AlertService(db)

@router.get("/", response_model=List[Alert])
async def get_user_alerts(
    current_user: UserResponse = Depends(get_current_user),
    alert_service: AlertService = Depends(get_alert_service)
):
    """Get all alerts for the current user"""
    return await alert_service.get_user_alerts(current_user.id)

@router.post("/", response_model=Alert)
async def create_alert(
    alert_data: AlertCreate,
    current_user: UserResponse = Depends(get_current_user),
    alert_service: AlertService = Depends(get_alert_service)
):
    """Create a new domain alert"""
    return await alert_service.create_alert(current_user.id, alert_data)

@router.put("/{alert_id}", response_model=Alert)
async def update_alert(
    alert_id: str,
    update_data: AlertUpdate,
    current_user: UserResponse = Depends(get_current_user),
    alert_service: AlertService = Depends(get_alert_service)
):
    """Update an existing alert"""
    try:
        return await alert_service.update_alert(alert_id, current_user.id, update_data)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{alert_id}")
async def delete_alert(
    alert_id: str,
    current_user: UserResponse = Depends(get_current_user),
    alert_service: AlertService = Depends(get_alert_service)
):
    """Delete an alert"""
    success = await alert_service.delete_alert(alert_id, current_user.id)
    if not success:
        raise HTTPException(status_code=404, detail="Alert not found")
    return {"message": "Alert deleted successfully"}