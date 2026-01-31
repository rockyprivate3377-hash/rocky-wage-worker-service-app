import requests
import sys
import json
from datetime import datetime

class WorkerServiceAPITester:
    def __init__(self, base_url="https://servicehive.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_url = f"{base_url}/api"
        self.tests_run = 0
        self.tests_passed = 0
        self.test_results = []

    def log_test(self, name, success, details=""):
        """Log test result"""
        self.tests_run += 1
        if success:
            self.tests_passed += 1
        
        result = {
            "test": name,
            "success": success,
            "details": details,
            "timestamp": datetime.now().isoformat()
        }
        self.test_results.append(result)
        
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} - {name}")
        if details:
            print(f"    Details: {details}")

    def run_test(self, name, method, endpoint, expected_status, data=None, params=None):
        """Run a single API test"""
        url = f"{self.api_url}/{endpoint}"
        headers = {'Content-Type': 'application/json'}

        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, params=params, timeout=10)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers, timeout=10)

            success = response.status_code == expected_status
            
            if success:
                try:
                    response_data = response.json()
                    details = f"Status: {response.status_code}, Response length: {len(response_data) if isinstance(response_data, list) else 'object'}"
                    self.log_test(name, True, details)
                    return True, response_data
                except:
                    details = f"Status: {response.status_code}, Response: {response.text[:100]}"
                    self.log_test(name, True, details)
                    return True, {}
            else:
                details = f"Expected {expected_status}, got {response.status_code}. Response: {response.text[:200]}"
                self.log_test(name, False, details)
                return False, {}

        except Exception as e:
            details = f"Error: {str(e)}"
            self.log_test(name, False, details)
            return False, {}

    def test_root_endpoint(self):
        """Test API root endpoint"""
        return self.run_test("API Root", "GET", "", 200)

    def test_service_categories(self):
        """Test service categories endpoint"""
        success, data = self.run_test("Service Categories", "GET", "service-categories", 200)
        
        if success and data:
            # Validate structure
            if isinstance(data, list) and len(data) > 0:
                category = data[0]
                required_fields = ['serviceCategoryId', 'serviceName', 'serviceSlug', 'serviceIcon']
                missing_fields = [field for field in required_fields if field not in category]
                
                if not missing_fields:
                    self.log_test("Categories Structure Validation", True, f"Found {len(data)} categories with correct structure")
                    return True, data
                else:
                    self.log_test("Categories Structure Validation", False, f"Missing fields: {missing_fields}")
            else:
                self.log_test("Categories Structure Validation", False, "Empty or invalid response")
        
        return False, []

    def test_workers_endpoint(self):
        """Test workers endpoint with various filters"""
        # Test basic workers endpoint
        success, data = self.run_test("Workers - All", "GET", "workers", 200, params={"city": "Omerga"})
        
        if success and data:
            if isinstance(data, list):
                self.log_test("Workers Structure Validation", True, f"Found {len(data)} workers")
                return True, data
            else:
                self.log_test("Workers Structure Validation", False, "Invalid response format")
        
        return False, []

    def test_workers_by_category(self, category_id):
        """Test workers filtered by category"""
        params = {"categoryId": category_id, "city": "Omerga"}
        success, data = self.run_test(f"Workers by Category ({category_id})", "GET", "workers", 200, params=params)
        return success, data

    def test_worker_search(self):
        """Test worker search functionality"""
        params = {"search": "plumber", "city": "Omerga"}
        success, data = self.run_test("Worker Search", "GET", "workers", 200, params=params)
        return success, data

    def test_worker_detail(self, worker_id):
        """Test individual worker detail endpoint"""
        success, data = self.run_test(f"Worker Detail ({worker_id})", "GET", f"workers/{worker_id}", 200)
        
        if success and data:
            required_fields = ['workerId', 'fullName', 'phoneNumber', 'whatsappNumber', 'address']
            missing_fields = [field for field in required_fields if field not in data]
            
            if not missing_fields:
                self.log_test("Worker Detail Structure", True, "All required fields present")
            else:
                self.log_test("Worker Detail Structure", False, f"Missing fields: {missing_fields}")
        
        return success, data

    def test_worker_reviews(self, worker_id):
        """Test worker reviews endpoint"""
        success, data = self.run_test(f"Worker Reviews ({worker_id})", "GET", f"workers/{worker_id}/reviews", 200)
        return success, data

    def test_create_review(self, worker_id):
        """Test creating a new review"""
        review_data = {
            "rating": 5,
            "reviewText": "Excellent service! Very professional and timely.",
            "reviewerName": "Test User"
        }
        
        success, data = self.run_test(f"Create Review ({worker_id})", "POST", f"workers/{worker_id}/reviews", 200, data=review_data)
        return success, data

    def run_comprehensive_test(self):
        """Run all tests in sequence"""
        print("🚀 Starting Comprehensive API Testing for Omerga Digital Worker Services")
        print("=" * 70)
        
        # Test 1: API Root
        self.test_root_endpoint()
        
        # Test 2: Service Categories
        categories_success, categories = self.test_service_categories()
        
        # Test 3: Workers endpoint
        workers_success, workers = self.test_workers_endpoint()
        
        # Test 4: Workers by category (if categories available)
        if categories_success and categories:
            first_category = categories[0]['serviceCategoryId']
            self.test_workers_by_category(first_category)
        
        # Test 5: Worker search
        self.test_worker_search()
        
        # Test 6: Worker detail (if workers available)
        if workers_success and workers:
            first_worker = workers[0]['workerId']
            worker_detail_success, worker_detail = self.test_worker_detail(first_worker)
            
            # Test 7: Worker reviews
            self.test_worker_reviews(first_worker)
            
            # Test 8: Create review (optional - might modify data)
            # self.test_create_review(first_worker)
        
        # Test 9: Error handling - non-existent worker
        self.run_test("Non-existent Worker", "GET", "workers/non-existent-id", 404)
        
        # Print summary
        print("\n" + "=" * 70)
        print("📊 TEST SUMMARY")
        print("=" * 70)
        print(f"Total Tests: {self.tests_run}")
        print(f"Passed: {self.tests_passed}")
        print(f"Failed: {self.tests_run - self.tests_passed}")
        print(f"Success Rate: {(self.tests_passed/self.tests_run)*100:.1f}%")
        
        # Print failed tests
        failed_tests = [test for test in self.test_results if not test['success']]
        if failed_tests:
            print("\n❌ FAILED TESTS:")
            for test in failed_tests:
                print(f"  - {test['test']}: {test['details']}")
        
        return self.tests_passed == self.tests_run

def main():
    tester = WorkerServiceAPITester()
    success = tester.run_comprehensive_test()
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())