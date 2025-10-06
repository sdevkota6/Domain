#!/usr/bin/env python3
"""
Comprehensive Backend API Tests for NameSnag Domain Discovery Platform
Tests all major endpoints including health checks, domain operations, and authentication
"""

import requests
import json
import os
from typing import Dict, Any, Optional
import uuid

class NameSnagAPITester:
    def __init__(self):
        # Get backend URL from frontend environment
        self.base_url = self._get_backend_url()
        self.session = requests.Session()
        self.auth_token = None
        self.test_user_email = f"testuser_{uuid.uuid4().hex[:8]}@example.com"
        self.test_user_password = "SecurePassword123!"
        
        print(f"🚀 Testing NameSnag API at: {self.base_url}")
        print(f"📧 Test user email: {self.test_user_email}")
        print("=" * 60)

    def _get_backend_url(self) -> str:
        """Get backend URL from frontend .env file"""
        try:
            with open('/app/frontend/.env', 'r') as f:
                for line in f:
                    if line.startswith('REACT_APP_BACKEND_URL='):
                        return line.split('=', 1)[1].strip()
        except FileNotFoundError:
            pass
        
        # Fallback
        return "https://brand-name-finder.preview.emergentagent.com"

    def make_request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        """Make HTTP request with proper error handling"""
        url = f"{self.base_url}{endpoint}"
        
        # Add auth header if token exists
        if self.auth_token and 'headers' not in kwargs:
            kwargs['headers'] = {}
        if self.auth_token:
            kwargs['headers']['Authorization'] = f"Bearer {self.auth_token}"
        
        try:
            response = self.session.request(method, url, timeout=30, **kwargs)
            return response
        except requests.exceptions.RequestException as e:
            print(f"❌ Request failed: {e}")
            raise

    def test_health_endpoints(self) -> Dict[str, bool]:
        """Test basic health check endpoints"""
        print("\n🏥 Testing Health Check Endpoints")
        results = {}
        
        # Test root endpoint
        try:
            response = self.make_request('GET', '/api/')
            if response.status_code == 200:
                data = response.json()
                if 'message' in data and 'version' in data:
                    print("✅ GET /api/ - OK")
                    results['root_endpoint'] = True
                else:
                    print("❌ GET /api/ - Invalid response structure")
                    results['root_endpoint'] = False
            else:
                print(f"❌ GET /api/ - Status: {response.status_code}")
                results['root_endpoint'] = False
        except Exception as e:
            print(f"❌ GET /api/ - Error: {e}")
            results['root_endpoint'] = False

        # Test health endpoint
        try:
            response = self.make_request('GET', '/api/health')
            if response.status_code == 200:
                data = response.json()
                if 'status' in data and data['status'] == 'healthy':
                    print("✅ GET /api/health - OK")
                    results['health_endpoint'] = True
                else:
                    print("❌ GET /api/health - Invalid response structure")
                    results['health_endpoint'] = False
            else:
                print(f"❌ GET /api/health - Status: {response.status_code}")
                results['health_endpoint'] = False
        except Exception as e:
            print(f"❌ GET /api/health - Error: {e}")
            results['health_endpoint'] = False

        return results

    def test_authentication_flow(self) -> Dict[str, bool]:
        """Test complete authentication flow"""
        print("\n🔐 Testing Authentication Flow")
        results = {}
        
        # Test user registration
        try:
            register_data = {
                "email": self.test_user_email,
                "password": self.test_user_password,
                "name": "Test User",
                "company": "Test Company"
            }
            
            response = self.make_request('POST', '/api/auth/register', json=register_data)
            if response.status_code == 200:
                data = response.json()
                if 'id' in data and 'email' in data and data['email'] == self.test_user_email:
                    print("✅ POST /api/auth/register - User created successfully")
                    results['user_registration'] = True
                else:
                    print("❌ POST /api/auth/register - Invalid response structure")
                    print(f"Response: {data}")
                    results['user_registration'] = False
            else:
                print(f"❌ POST /api/auth/register - Status: {response.status_code}")
                print(f"Response: {response.text}")
                results['user_registration'] = False
        except Exception as e:
            print(f"❌ POST /api/auth/register - Error: {e}")
            results['user_registration'] = False

        # Test user login
        try:
            login_data = {
                "email": self.test_user_email,
                "password": self.test_user_password
            }
            
            response = self.make_request('POST', '/api/auth/login', json=login_data)
            if response.status_code == 200:
                data = response.json()
                if 'access_token' in data and 'user' in data:
                    self.auth_token = data['access_token']
                    print("✅ POST /api/auth/login - Login successful")
                    results['user_login'] = True
                else:
                    print("❌ POST /api/auth/login - Invalid response structure")
                    print(f"Response: {data}")
                    results['user_login'] = False
            else:
                print(f"❌ POST /api/auth/login - Status: {response.status_code}")
                print(f"Response: {response.text}")
                results['user_login'] = False
        except Exception as e:
            print(f"❌ POST /api/auth/login - Error: {e}")
            results['user_login'] = False

        # Test getting current user profile (requires auth)
        if self.auth_token:
            try:
                response = self.make_request('GET', '/api/auth/me')
                if response.status_code == 200:
                    data = response.json()
                    if 'id' in data and 'email' in data:
                        print("✅ GET /api/auth/me - Profile retrieved successfully")
                        results['user_profile'] = True
                    else:
                        print("❌ GET /api/auth/me - Invalid response structure")
                        results['user_profile'] = False
                else:
                    print(f"❌ GET /api/auth/me - Status: {response.status_code}")
                    results['user_profile'] = False
            except Exception as e:
                print(f"❌ GET /api/auth/me - Error: {e}")
                results['user_profile'] = False
        else:
            results['user_profile'] = False

        return results

    def test_domain_endpoints(self) -> Dict[str, bool]:
        """Test domain-related endpoints"""
        print("\n🌐 Testing Domain Endpoints")
        results = {}
        
        # Test getting domains list
        try:
            response = self.make_request('GET', '/api/domains/')
            if response.status_code == 200:
                data = response.json()
                if 'domains' in data and 'total' in data and 'page' in data:
                    domains = data['domains']
                    if len(domains) > 0:
                        print(f"✅ GET /api/domains/ - Retrieved {len(domains)} domains")
                        results['domains_list'] = True
                        
                        # Verify domain structure
                        first_domain = domains[0]
                        required_fields = ['id', 'domain', 'snag_score', 'trust_flow', 'categories']
                        if all(field in first_domain for field in required_fields):
                            print("✅ Domain structure validation - OK")
                            results['domain_structure'] = True
                        else:
                            print("❌ Domain structure validation - Missing required fields")
                            results['domain_structure'] = False
                    else:
                        print("❌ GET /api/domains/ - No domains returned")
                        results['domains_list'] = False
                        results['domain_structure'] = False
                else:
                    print("❌ GET /api/domains/ - Invalid response structure")
                    print(f"Response keys: {data.keys()}")
                    results['domains_list'] = False
                    results['domain_structure'] = False
            else:
                print(f"❌ GET /api/domains/ - Status: {response.status_code}")
                print(f"Response: {response.text}")
                results['domains_list'] = False
                results['domain_structure'] = False
        except Exception as e:
            print(f"❌ GET /api/domains/ - Error: {e}")
            results['domains_list'] = False
            results['domain_structure'] = False

        # Test getting featured domain
        try:
            response = self.make_request('GET', '/api/domains/featured')
            if response.status_code == 200:
                data = response.json()
                if 'domain' in data and 'snag_score' in data:
                    print(f"✅ GET /api/domains/featured - Featured domain: {data['domain']}")
                    results['featured_domain'] = True
                else:
                    print("❌ GET /api/domains/featured - Invalid response structure")
                    results['featured_domain'] = False
            else:
                print(f"❌ GET /api/domains/featured - Status: {response.status_code}")
                results['featured_domain'] = False
        except Exception as e:
            print(f"❌ GET /api/domains/featured - Error: {e}")
            results['featured_domain'] = False

        # Test platform statistics
        try:
            response = self.make_request('GET', '/api/domains/stats/overview')
            if response.status_code == 200:
                data = response.json()
                expected_keys = ['domains_analyzed', 'daily_analysis', 'surface_rate', 'junk_filtered']
                if all(key in data for key in expected_keys):
                    print("✅ GET /api/domains/stats/overview - Statistics retrieved")
                    results['platform_stats'] = True
                else:
                    print("❌ GET /api/domains/stats/overview - Missing expected statistics")
                    results['platform_stats'] = False
            else:
                print(f"❌ GET /api/domains/stats/overview - Status: {response.status_code}")
                results['platform_stats'] = False
        except Exception as e:
            print(f"❌ GET /api/domains/stats/overview - Error: {e}")
            results['platform_stats'] = False

        # Test domain filtering and pagination
        try:
            response = self.make_request('GET', '/api/domains/?min_snag_score=70&limit=5')
            if response.status_code == 200:
                data = response.json()
                if 'domains' in data and len(data['domains']) <= 5:
                    # Check if filtering worked
                    all_high_score = all(domain['snag_score'] >= 70 for domain in data['domains'])
                    if all_high_score:
                        print("✅ Domain filtering and pagination - OK")
                        results['domain_filtering'] = True
                    else:
                        print("❌ Domain filtering - Score filter not working")
                        results['domain_filtering'] = False
                else:
                    print("❌ Domain pagination - Invalid response")
                    results['domain_filtering'] = False
            else:
                print(f"❌ Domain filtering - Status: {response.status_code}")
                results['domain_filtering'] = False
        except Exception as e:
            print(f"❌ Domain filtering - Error: {e}")
            results['domain_filtering'] = False

        return results

    def test_domain_analysis(self) -> Dict[str, bool]:
        """Test domain analysis functionality (requires auth)"""
        print("\n🔍 Testing Domain Analysis")
        results = {}
        
        if not self.auth_token:
            print("❌ Domain analysis requires authentication - skipping")
            return {'domain_analysis': False}

        try:
            # Test analyzing a new domain
            analysis_data = {
                "domain": f"testdomain{uuid.uuid4().hex[:6]}.com"
            }
            
            response = self.make_request('POST', '/api/domains/analyze', json=analysis_data)
            if response.status_code == 200:
                data = response.json()
                required_fields = ['domain', 'snag_score', 'trust_flow', 'analysis', 'categories']
                if all(field in data for field in required_fields):
                    print(f"✅ POST /api/domains/analyze - Domain analyzed: {data['domain']}")
                    results['domain_analysis'] = True
                    
                    # Test getting the analyzed domain by ID
                    domain_id = data['id']
                    response = self.make_request('GET', f'/api/domains/{domain_id}')
                    if response.status_code == 200:
                        print("✅ GET /api/domains/{id} - Domain retrieved by ID")
                        results['domain_by_id'] = True
                    else:
                        print(f"❌ GET /api/domains/{domain_id} - Status: {response.status_code}")
                        results['domain_by_id'] = False
                else:
                    print("❌ POST /api/domains/analyze - Invalid response structure")
                    results['domain_analysis'] = False
                    results['domain_by_id'] = False
            else:
                print(f"❌ POST /api/domains/analyze - Status: {response.status_code}")
                print(f"Response: {response.text}")
                results['domain_analysis'] = False
                results['domain_by_id'] = False
        except Exception as e:
            print(f"❌ POST /api/domains/analyze - Error: {e}")
            results['domain_analysis'] = False
            results['domain_by_id'] = False

        return results

    def test_error_handling(self) -> Dict[str, bool]:
        """Test error handling for various scenarios"""
        print("\n⚠️  Testing Error Handling")
        results = {}
        
        # Test invalid endpoint
        try:
            response = self.make_request('GET', '/api/nonexistent')
            if response.status_code == 404:
                print("✅ 404 handling - OK")
                results['404_handling'] = True
            else:
                print(f"❌ 404 handling - Expected 404, got {response.status_code}")
                results['404_handling'] = False
        except Exception as e:
            print(f"❌ 404 handling - Error: {e}")
            results['404_handling'] = False

        # Test duplicate user registration
        try:
            register_data = {
                "email": self.test_user_email,  # Same email as before
                "password": "AnotherPassword123!"
            }
            
            response = self.make_request('POST', '/api/auth/register', json=register_data)
            if response.status_code == 400:
                print("✅ Duplicate registration handling - OK")
                results['duplicate_user'] = True
            else:
                print(f"❌ Duplicate registration - Expected 400, got {response.status_code}")
                results['duplicate_user'] = False
        except Exception as e:
            print(f"❌ Duplicate registration - Error: {e}")
            results['duplicate_user'] = False

        # Test invalid login credentials
        try:
            login_data = {
                "email": "nonexistent@example.com",
                "password": "wrongpassword"
            }
            
            response = self.make_request('POST', '/api/auth/login', json=login_data)
            if response.status_code == 401:
                print("✅ Invalid login handling - OK")
                results['invalid_login'] = True
            else:
                print(f"❌ Invalid login - Expected 401, got {response.status_code}")
                results['invalid_login'] = False
        except Exception as e:
            print(f"❌ Invalid login - Error: {e}")
            results['invalid_login'] = False

        return results

    def run_all_tests(self) -> Dict[str, Any]:
        """Run all tests and return comprehensive results"""
        print("🧪 Starting NameSnag API Comprehensive Testing")
        print("=" * 60)
        
        all_results = {}
        
        # Run test suites
        all_results.update(self.test_health_endpoints())
        all_results.update(self.test_authentication_flow())
        all_results.update(self.test_domain_endpoints())
        all_results.update(self.test_domain_analysis())
        all_results.update(self.test_error_handling())
        
        # Summary
        print("\n" + "=" * 60)
        print("📊 TEST RESULTS SUMMARY")
        print("=" * 60)
        
        passed = sum(1 for result in all_results.values() if result)
        total = len(all_results)
        
        for test_name, result in all_results.items():
            status = "✅ PASS" if result else "❌ FAIL"
            print(f"{status} {test_name.replace('_', ' ').title()}")
        
        print(f"\n🎯 Overall: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
        
        if passed == total:
            print("🎉 All tests passed! NameSnag API is working correctly.")
        else:
            print("⚠️  Some tests failed. Please check the issues above.")
        
        return all_results

def main():
    """Main test execution"""
    tester = NameSnagAPITester()
    results = tester.run_all_tests()
    
    # Return exit code based on results
    failed_tests = [name for name, result in results.items() if not result]
    if failed_tests:
        print(f"\n❌ Failed tests: {', '.join(failed_tests)}")
        return 1
    else:
        print("\n✅ All tests passed successfully!")
        return 0

if __name__ == "__main__":
    exit(main())