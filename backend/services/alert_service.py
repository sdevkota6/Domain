from typing import List
from motor.motor_asyncio import AsyncIOMotorDatabase
from models.alert import Alert, AlertCreate, AlertUpdate
from models.domain import Domain
from datetime import datetime

class AlertService:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db

    async def create_alert(self, user_id: str, alert_data: AlertCreate) -> Alert:
        """Create a new domain alert for user"""
        alert = Alert(
            user_id=user_id,
            name=alert_data.name,
            criteria=alert_data.criteria
        )
        
        await self.db.alerts.insert_one(alert.dict())
        return alert

    async def get_user_alerts(self, user_id: str) -> List[Alert]:
        """Get all alerts for a user"""
        cursor = self.db.alerts.find({"user_id": user_id}).sort("created_at", -1)
        alerts = []
        async for doc in cursor:
            alerts.append(Alert(**doc))
        return alerts

    async def update_alert(self, alert_id: str, user_id: str, update_data: AlertUpdate) -> Alert:
        """Update an existing alert"""
        # Verify alert belongs to user
        alert_doc = await self.db.alerts.find_one({"id": alert_id, "user_id": user_id})
        if not alert_doc:
            raise ValueError("Alert not found")

        # Prepare update data
        update_dict = {}
        if update_data.name is not None:
            update_dict["name"] = update_data.name
        if update_data.criteria is not None:
            update_dict["criteria"] = update_data.criteria.dict()
        if update_data.is_active is not None:
            update_dict["is_active"] = update_data.is_active

        # Update in database
        await self.db.alerts.update_one(
            {"id": alert_id},
            {"$set": update_dict}
        )

        # Return updated alert
        updated_doc = await self.db.alerts.find_one({"id": alert_id})
        return Alert(**updated_doc)

    async def delete_alert(self, alert_id: str, user_id: str) -> bool:
        """Delete an alert"""
        result = await self.db.alerts.delete_one({"id": alert_id, "user_id": user_id})
        return result.deleted_count > 0

    async def check_domain_against_alerts(self, domain: Domain) -> List[str]:
        """Check if domain matches any active alerts and return matching alert IDs"""
        matching_alerts = []
        
        # Get all active alerts
        cursor = self.db.alerts.find({"is_active": True})
        
        async for alert_doc in cursor:
            alert = Alert(**alert_doc)
            if self._domain_matches_criteria(domain, alert.criteria):
                matching_alerts.append(alert.id)
                
                # Update alert's last match and count
                await self.db.alerts.update_one(
                    {"id": alert.id},
                    {
                        "$set": {"last_match": datetime.utcnow()},
                        "$inc": {"matches_count": 1}
                    }
                )
        
        return matching_alerts

    def _domain_matches_criteria(self, domain: Domain, criteria) -> bool:
        """Check if domain matches alert criteria"""
        # Check SnagScore
        if criteria.min_snag_score and domain.snag_score < criteria.min_snag_score:
            return False
        if criteria.max_snag_score and domain.snag_score > criteria.max_snag_score:
            return False
        
        # Check TLDs
        if criteria.tlds and domain.tld not in criteria.tlds:
            return False
        
        # Check Trust Flow
        if criteria.min_trust_flow and domain.trust_flow < criteria.min_trust_flow:
            return False
        
        # Check keywords in domain name
        if criteria.keywords:
            domain_lower = domain.domain.lower()
            if not any(keyword.lower() in domain_lower for keyword in criteria.keywords):
                return False
        
        # Check categories
        if criteria.categories:
            if not any(cat in domain.categories for cat in criteria.categories):
                return False
        
        return True