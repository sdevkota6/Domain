from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from services.domain_service import DomainService
from services.alert_service import AlertService
from models.domain import Domain, DomainSearch, DomainCreate
from models.user import UserResponse
from motor.motor_asyncio import AsyncIOMotorDatabase
from database import get_database
from routes.auth_routes import get_current_user

router = APIRouter(prefix="/api/domains", tags=["domains"])

def get_domain_service(db: AsyncIOMotorDatabase = Depends(get_database)) -> DomainService:
    return DomainService(db)

def get_alert_service(db: AsyncIOMotorDatabase = Depends(get_database)) -> AlertService:
    return AlertService(db)

@router.get("/", response_model=dict)
async def get_domains(
    query: Optional[str] = Query(None, description="Search query"),
    min_snag_score: Optional[int] = Query(None, description="Minimum SnagScore"),
    max_snag_score: Optional[int] = Query(None, description="Maximum SnagScore"),
    tlds: Optional[str] = Query(None, description="Comma-separated TLDs"),
    min_trust_flow: Optional[int] = Query(None, description="Minimum Trust Flow"),
    categories: Optional[str] = Query(None, description="Comma-separated categories"),
    page: int = Query(1, description="Page number"),
    limit: int = Query(20, description="Items per page"),
    domain_service: DomainService = Depends(get_domain_service)
):
    """Get paginated list of domains with optional filtering"""
    
    # Parse comma-separated values
    tld_list = tlds.split(",") if tlds else None
    category_list = categories.split(",") if categories else None
    
    search_params = DomainSearch(
        query=query,
        min_snag_score=min_snag_score,
        max_snag_score=max_snag_score,
        tlds=tld_list,
        min_trust_flow=min_trust_flow,
        categories=category_list,
        page=page,
        limit=limit
    )
    
    domains, total = await domain_service.get_domains(search_params)
    
    return {
        "domains": domains,
        "total": total,
        "page": page,
        "limit": limit,
        "pages": (total + limit - 1) // limit
    }

@router.get("/featured", response_model=Domain)
async def get_featured_domain(
    domain_service: DomainService = Depends(get_domain_service)
):
    """Get featured domain for homepage preview"""
    domain = await domain_service.get_featured_domain()
    if not domain:
        raise HTTPException(status_code=404, detail="No featured domain available")
    return domain

@router.get("/{domain_id}", response_model=Domain)
async def get_domain_by_id(
    domain_id: str,
    domain_service: DomainService = Depends(get_domain_service)
):
    """Get detailed domain analysis by ID"""
    domain = await domain_service.get_domain_by_id(domain_id)
    if not domain:
        raise HTTPException(status_code=404, detail="Domain not found")
    return domain

@router.post("/analyze", response_model=Domain)
async def analyze_domain(
    domain_data: DomainCreate,
    domain_service: DomainService = Depends(get_domain_service),
    alert_service: AlertService = Depends(get_alert_service),
    current_user: UserResponse = Depends(get_current_user)
):
    """Request analysis of a new domain"""
    # Analyze the domain
    domain = await domain_service.analyze_domain(domain_data)
    
    # Check against user alerts
    await alert_service.check_domain_against_alerts(domain)
    
    return domain

@router.get("/stats/overview")
async def get_platform_stats(
    domain_service: DomainService = Depends(get_domain_service)
):
    """Get platform statistics for homepage"""
    return await domain_service.get_platform_stats()