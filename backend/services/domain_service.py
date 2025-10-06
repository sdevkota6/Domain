from typing import List, Optional
from motor.motor_asyncio import AsyncIOMotorDatabase
from models.domain import Domain, DomainSearch, DomainCreate
from datetime import datetime
import random

class DomainService:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db

    async def get_domains(self, search_params: DomainSearch) -> tuple[List[Domain], int]:
        """Get paginated list of domains with optional filtering"""
        query = {"status": "active"}
        
        # Apply filters
        if search_params.query:
            query["$or"] = [
                {"domain": {"$regex": search_params.query, "$options": "i"}},
                {"categories": {"$in": [search_params.query]}}
            ]
        
        if search_params.min_snag_score:
            query["snag_score"] = {"$gte": search_params.min_snag_score}
        
        if search_params.max_snag_score:
            if "snag_score" in query:
                query["snag_score"]["$lte"] = search_params.max_snag_score
            else:
                query["snag_score"] = {"$lte": search_params.max_snag_score}
        
        if search_params.tlds:
            query["tld"] = {"$in": search_params.tlds}
        
        if search_params.min_trust_flow:
            query["trust_flow"] = {"$gte": search_params.min_trust_flow}
        
        if search_params.categories:
            query["categories"] = {"$in": search_params.categories}

        # Get total count
        total = await self.db.domains.count_documents(query)
        
        # Get paginated results
        skip = (search_params.page - 1) * search_params.limit
        cursor = self.db.domains.find(query).skip(skip).limit(search_params.limit).sort("snag_score", -1)
        
        domains = []
        async for doc in cursor:
            domains.append(Domain(**doc))
        
        return domains, total

    async def get_domain_by_id(self, domain_id: str) -> Optional[Domain]:
        """Get detailed domain analysis by ID"""
        doc = await self.db.domains.find_one({"id": domain_id})
        return Domain(**doc) if doc else None

    async def get_featured_domain(self) -> Optional[Domain]:
        """Get a featured domain for preview"""
        # Get a high-scoring domain for preview
        doc = await self.db.domains.find_one({"snag_score": {"$gte": 70}})
        return Domain(**doc) if doc else None

    async def analyze_domain(self, domain_data: DomainCreate) -> Domain:
        """Analyze a new domain (mock implementation)"""
        domain_name = domain_data.domain.lower()
        
        # Mock domain analysis - in real implementation, this would call external APIs
        mock_domain = self._generate_mock_analysis(domain_name)
        
        # Check if domain already exists
        existing = await self.db.domains.find_one({"domain": domain_name})
        if existing:
            return Domain(**existing)
        
        # Save to database
        await self.db.domains.insert_one(mock_domain.dict())
        return mock_domain

    async def get_platform_stats(self) -> dict:
        """Get platform statistics for homepage"""
        total_domains = await self.db.domains.count_documents({"status": "active"})
        
        return {
            "domains_analyzed": f"{total_domains:,}+" if total_domains > 0 else "170,000+",
            "daily_analysis": "50,000+",
            "surface_rate": "< 25%",
            "junk_filtered": "100%"
        }

    def _generate_mock_analysis(self, domain_name: str) -> Domain:
        """Generate realistic mock domain analysis"""
        import re
        
        # Extract basic info
        tld = "." + domain_name.split('.')[-1] if '.' in domain_name else '.com'
        name_only = domain_name.replace(tld, '') if '.' in domain_name else domain_name
        length = len(name_only)
        
        # Generate realistic scores
        snag_score = random.randint(45, 95)
        trust_flow = random.randint(15, 45)
        citation_flow = random.randint(10, 40)
        brandability = random.randint(60, 95)
        
        # Determine categories based on domain name
        categories = self._categorize_domain(name_only)
        
        # Generate analysis
        analysis = self._generate_domain_analysis(name_only, snag_score, categories)
        
        return Domain(
            domain=domain_name,
            tld=tld,
            length=length,
            snag_score=snag_score,
            trust_flow=trust_flow,
            citation_flow=citation_flow,
            backlinks={
                "domains": random.randint(20, 80),
                "total": random.randint(30, 120)
            },
            age={
                "years": random.randint(5, 25),
                "expiry_date": f"20{random.randint(24, 26)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}"
            },
            brandability=brandability,
            categories=categories,
            analysis=analysis,
            spam_score=random.randint(0, 5)
        )

    def _categorize_domain(self, domain_name: str) -> List[str]:
        """Categorize domain based on name"""
        categories = []
        
        tech_keywords = ['tech', 'app', 'software', 'digital', 'web', 'online', 'cloud', 'data']
        business_keywords = ['corp', 'company', 'business', 'enterprise', 'solutions', 'services']
        health_keywords = ['health', 'medical', 'care', 'wellness', 'fitness', 'life']
        finance_keywords = ['finance', 'money', 'bank', 'invest', 'capital', 'fund']
        
        name_lower = domain_name.lower()
        
        if any(keyword in name_lower for keyword in tech_keywords):
            categories.append('Technology')
        if any(keyword in name_lower for keyword in business_keywords):
            categories.append('Business')
        if any(keyword in name_lower for keyword in health_keywords):
            categories.append('Health')
        if any(keyword in name_lower for keyword in finance_keywords):
            categories.append('Finance')
        
        # Default categories if none match
        if not categories:
            categories = ['General', 'Business']
            
        return categories

    def _generate_domain_analysis(self, domain_name: str, snag_score: int, categories: List[str]) -> dict:
        """Generate AI-style analysis for domain"""
        rating = "Excellent" if snag_score >= 85 else "Good" if snag_score >= 70 else "Average" if snag_score >= 50 else "Below Average"
        
        return {
            "summary": f"{domain_name.capitalize()}.com is a {len(domain_name)}-character domain with {'strong' if snag_score >= 70 else 'moderate'} commercial potential. The domain shows {'excellent' if snag_score >= 85 else 'good' if snag_score >= 70 else 'average'} brandability and SEO metrics, making it suitable for {categories[0].lower()} ventures.",
            "strengths": [
                f"{'Short and memorable' if len(domain_name) <= 8 else 'Descriptive and brandable'} domain name",
                f"Strong commercial appeal in {categories[0].lower()} sector",
                f"Good trust metrics and SEO potential",
                f"{'Premium' if '.com' in domain_name else 'Standard'} TLD extension"
            ],
            "weaknesses": [
                "Limited to specific industry niche" if len(categories) == 1 else "Broad market appeal may dilute focus",
                "Competition in saturated market" if snag_score < 70 else "High value may increase acquisition cost",
                "Requires branding investment" if len(domain_name) > 10 else "May need trademark verification"
            ],
            "use_cases": [
                f"{categories[0]} startup or established company",
                f"E-commerce platform in {categories[0].lower()} space",
                f"Professional services and consulting",
                f"Digital marketing and brand development"
            ],
            "rating": rating
        }