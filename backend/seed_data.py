"""
Seed database with sample domain data for NameSnag
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
from models.domain import Domain, DomainAnalysis, BacklinkData, AgeData
from datetime import datetime

# Sample domain data matching the original NameSnag content
SAMPLE_DOMAINS = [
    {
        "domain": "fatwear.com",
        "tld": ".com",
        "length": 7,
        "snag_score": 71,
        "trust_flow": 24,
        "citation_flow": 13,
        "backlinks": BacklinkData(domains=30, total=42),
        "age": AgeData(years=26, expiry_date="2025-09-01"),
        "brandability": 85,
        "categories": ["Apparel", "Fitness"],
        "analysis": DomainAnalysis(
            summary="Fatwear.com is a concise, seven-character domain with strong brandability and a solid trust flow, making it a promising asset for niche apparel or fitness-related ventures. Its 26-year age adds credibility and SEO value, while the name suggests a focus on plus-size or specialized clothing.",
            strengths=[
                "Short and memorable with only 7 characters",
                "Strong brandability score of 85/100",
                "Established domain age of 26 years",
                "Good trust flow (TF 24) indicating quality backlinks"
            ],
            weaknesses=[
                "Moderate citation flow (CF 13) suggests limited backlink diversity",
                "Name may limit appeal to plus-size or niche markets only",
                "Potential for confusion with 'fat' as a negative term",
                "No data on spam but TF/CF ratio should be monitored"
            ],
            use_cases=[
                "Plus-size clothing brand or e-commerce store",
                "Fitness apparel targeting body positivity",
                "Health and wellness blog focused on diverse body types",
                "Niche fashion line emphasizing comfort and style"
            ],
            rating="Good"
        ),
        "spam_score": 0,
        "status": "active"
    },
    {
        "domain": "techflow.io",
        "tld": ".io",
        "length": 8,
        "snag_score": 84,
        "trust_flow": 31,
        "citation_flow": 28,
        "backlinks": BacklinkData(domains=45, total=67),
        "age": AgeData(years=8, expiry_date="2025-11-15"),
        "brandability": 92,
        "categories": ["Technology", "Software"],
        "analysis": DomainAnalysis(
            summary="TechFlow.io represents an excellent opportunity in the technology sector with high brandability and strong SEO metrics. The .io extension is preferred by tech startups and the 8-character length makes it memorable and professional.",
            strengths=[
                "Premium .io extension favored by tech companies",
                "High brandability score of 92/100",
                "Strong trust flow (TF 31) and citation flow (CF 28)",
                "Perfect for technology and software brands"
            ],
            weaknesses=[
                "Younger domain at 8 years compared to .com counterparts",
                "Competitive tech market requires strong branding",
                ".io domains can be more expensive to maintain"
            ],
            use_cases=[
                "SaaS platform or tech startup",
                "Developer tools and APIs",
                "Tech blog or news platform",
                "Software development agency"
            ],
            rating="Excellent"
        ),
        "spam_score": 0,
        "status": "active"
    },
    {
        "domain": "greenvibe.com",
        "tld": ".com",
        "length": 9,
        "snag_score": 78,
        "trust_flow": 27,
        "citation_flow": 22,
        "backlinks": BacklinkData(domains=38, total=55),
        "age": AgeData(years=12, expiry_date="2025-07-20"),
        "brandability": 88,
        "categories": ["Environment", "Lifestyle"],
        "analysis": DomainAnalysis(
            summary="GreenVibe.com captures the essence of environmental consciousness and sustainable living with strong commercial appeal. The domain combines environmental themes with positive energy, making it ideal for eco-friendly brands.",
            strengths=[
                "Memorable 9-character brandable name",
                "Strong environmental and lifestyle positioning",
                "Good trust metrics indicating quality content history",
                "Versatile for multiple green industry applications"
            ],
            weaknesses=[
                "Competitive environmental market space",
                "May require clear niche positioning",
                "Brandability depends on consistent messaging"
            ],
            use_cases=[
                "Sustainable products e-commerce store",
                "Environmental blog or news site",
                "Green technology company",
                "Eco-friendly lifestyle brand"
            ],
            rating="Good"
        ),
        "spam_score": 1,
        "status": "active"
    },
    {
        "domain": "cloudninja.com",
        "tld": ".com",
        "length": 10,
        "snag_score": 89,
        "trust_flow": 35,
        "citation_flow": 31,
        "backlinks": BacklinkData(domains=52, total=78),
        "age": AgeData(years=15, expiry_date="2025-12-03"),
        "brandability": 94,
        "categories": ["Technology", "Cloud"],
        "analysis": DomainAnalysis(
            summary="CloudNinja.com represents premium positioning in the cloud computing space with exceptional brandability and SEO strength. The ninja metaphor suggests expertise, stealth, and precision in cloud services.",
            strengths=[
                "Premium .com with exceptional brandability (94/100)",
                "Strong authority metrics (TF 35, CF 31)",
                "Perfect positioning for cloud computing market",
                "Memorable and action-oriented branding"
            ],
            weaknesses=[
                "Longer domain requires careful typography",
                "High competition in cloud services market",
                "Premium pricing expected due to high metrics"
            ],
            use_cases=[
                "Cloud services and infrastructure company",
                "DevOps and automation platform",
                "Cloud consulting and migration services",
                "Enterprise cloud solutions provider"
            ],
            rating="Excellent"
        ),
        "spam_score": 0,
        "status": "active"
    }
]

async def seed_database():
    """Seed the database with sample domain data"""
    # Connect to MongoDB
    mongo_url = os.environ.get('MONGO_URL')
    db_name = os.environ.get('DB_NAME', 'namesnag')
    
    if not mongo_url:
        print("Error: MONGO_URL environment variable not set")
        return
    
    client = AsyncIOMotorClient(mongo_url)
    db = client[db_name]
    
    try:
        # Clear existing domains
        await db.domains.delete_many({})
        print("Cleared existing domain data")
        
        # Insert sample domains
        for domain_data in SAMPLE_DOMAINS:
            domain = Domain(**domain_data)
            await db.domains.insert_one(domain.dict())
            print(f"Inserted domain: {domain.domain}")
        
        print(f"\nSuccessfully seeded database with {len(SAMPLE_DOMAINS)} domains")
        
        # Verify insertion
        count = await db.domains.count_documents({})
        print(f"Total domains in database: {count}")
        
    except Exception as e:
        print(f"Error seeding database: {e}")
    
    finally:
        client.close()

if __name__ == "__main__":
    import sys
    sys.path.append('/app/backend')
    asyncio.run(seed_database())