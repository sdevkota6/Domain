import os
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

# Global database client
client: AsyncIOMotorClient = None
database: AsyncIOMotorDatabase = None

async def connect_to_mongo():
    """Create database connection"""
    global client, database
    mongo_url = os.environ.get('MONGO_URL')
    db_name = os.environ.get('DB_NAME', 'namesnag')
    
    client = AsyncIOMotorClient(mongo_url)
    database = client[db_name]
    
    # Create indexes for better performance
    await create_indexes()

async def close_mongo_connection():
    """Close database connection"""
    global client
    if client:
        client.close()

async def create_indexes():
    """Create database indexes for better performance"""
    global database
    
    if database is not None:
        # Domain indexes
        await database.domains.create_index("domain", unique=True)
        await database.domains.create_index("snag_score")
        await database.domains.create_index("trust_flow")
        await database.domains.create_index("categories")
        await database.domains.create_index("status")
        
        # User indexes
        await database.users.create_index("email", unique=True)
        await database.users.create_index("id", unique=True)
        
        # Alert indexes
        await database.alerts.create_index("user_id")
        await database.alerts.create_index("is_active")

def get_database() -> AsyncIOMotorDatabase:
    """Dependency to get database connection"""
    return database