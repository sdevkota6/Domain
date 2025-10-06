# NameSnag Backend Implementation Contracts

## API Endpoints Structure

### 1. Domain Management
```
GET /api/domains - Get paginated list of analyzed domains
GET /api/domains/{domain_id} - Get detailed domain analysis
GET /api/domains/search?q={query}&filters={} - Search domains with filters
POST /api/domains/analyze - Request analysis of a new domain
```

### 2. User Management
```
POST /api/auth/register - User registration
POST /api/auth/login - User login
GET /api/auth/me - Get current user profile
PUT /api/auth/me - Update user profile
POST /api/auth/logout - User logout
```

### 3. Subscription Management
```
GET /api/subscriptions/plans - Get available subscription plans
POST /api/subscriptions/subscribe - Subscribe to a plan
GET /api/subscriptions/current - Get current user subscription
POST /api/subscriptions/cancel - Cancel subscription
```

### 4. Alert Management
```
GET /api/alerts - Get user's domain alerts
POST /api/alerts - Create new domain alert
PUT /api/alerts/{alert_id} - Update alert criteria
DELETE /api/alerts/{alert_id} - Delete alert
```

### 5. Analytics & Stats
```
GET /api/stats/overview - Get platform statistics (170k+ domains etc.)
GET /api/stats/user - Get user-specific statistics
```

## Database Models

### Domain Model
```python
{
    "_id": ObjectId,
    "domain": "fatwear.com",
    "tld": ".com",
    "length": 7,
    "snag_score": 71,
    "trust_flow": 24,
    "citation_flow": 13,
    "backlinks": {
        "domains": 30,
        "total": 42
    },
    "age": {
        "years": 26,
        "expiry_date": "2025-09-01"
    },
    "brandability": 85,
    "categories": ["Apparel", "Fitness"],
    "analysis": {
        "summary": "...",
        "strengths": [...],
        "weaknesses": [...],
        "use_cases": [...],
        "rating": "Good"
    },
    "spam_score": 0,
    "created_at": datetime,
    "updated_at": datetime,
    "status": "active" | "pending" | "sold"
}
```

### User Model
```python
{
    "_id": ObjectId,
    "email": "user@example.com",
    "password_hash": "...",
    "subscription": {
        "plan": "monthly" | "yearly" | "free_trial",
        "status": "active" | "cancelled" | "expired",
        "started_at": datetime,
        "expires_at": datetime
    },
    "profile": {
        "name": "John Doe",
        "company": "SEO Agency"
    },
    "usage": {
        "searches": 150,
        "alerts": 5
    },
    "created_at": datetime,
    "last_login": datetime
}
```

### Alert Model
```python
{
    "_id": ObjectId,
    "user_id": ObjectId,
    "name": "High Value Domains",
    "criteria": {
        "min_snag_score": 70,
        "tlds": [".com", ".net"],
        "keywords": ["tech", "app"],
        "min_trust_flow": 20,
        "max_age": null
    },
    "is_active": true,
    "matches_count": 12,
    "last_match": datetime,
    "created_at": datetime
}
```

## Mocked Data Currently in Frontend (mock/data.js)
- `mockDomains` - Sample domain data with analysis
- `mockStats` - Platform statistics  
- `mockAlerts` - User alert configurations
- `mockUser` - User profile and subscription data

## Frontend Integration Plan

### Replace Mock Data With API Calls
1. **Hero stats section** → `/api/stats/overview`
2. **Domain analysis preview** → `/api/domains?featured=true`  
3. **Domain search/filtering** → `/api/domains/search`
4. **User authentication** → `/api/auth/*` endpoints
5. **Subscription management** → `/api/subscriptions/*`
6. **Alert management** → `/api/alerts/*`

### Authentication Flow
- Implement JWT-based authentication
- Add protected routes for authenticated features
- Store user session in localStorage/cookies
- Add login/register modals

### State Management
- Use React Context for user authentication state
- Implement loading states for API calls
- Add error handling for failed requests
- Cache frequently accessed data

## Implementation Priority
1. **Phase 1**: Core domain management and analysis APIs
2. **Phase 2**: User authentication and basic profile management  
3. **Phase 3**: Subscription system integration
4. **Phase 4**: Alert system and notifications
5. **Phase 5**: Advanced filtering and search functionality

## External Integrations Needed
- Domain analysis APIs (or mock intelligent analysis)
- Email service for alerts (SendGrid/similar)
- Payment processing for subscriptions (Stripe)
- Domain availability checking APIs

## Testing Strategy
- Unit tests for domain analysis logic
- Integration tests for API endpoints
- Frontend testing for user workflows
- End-to-end testing for complete user journeys