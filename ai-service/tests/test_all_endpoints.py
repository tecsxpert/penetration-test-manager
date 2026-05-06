import requests
import time
import json

BASE_URL = "http://localhost:5000"

def test_endpoint(name, method, path, payload=None):
    print(f"\n--- Testing {name} ({method} {path}) ---")
    start_time = time.time()
    try:
        if method == "GET":
            response = requests.get(f"{BASE_URL}{path}")
        else:
            response = requests.post(f"{BASE_URL}{path}", json=payload)
            
        elapsed = time.time() - start_time
        print(f"Status Code: {response.status_code}")
        print(f"Response Time: {elapsed:.3f} seconds")
        print(f"Response Body: {json.dumps(response.json(), indent=2)}")
        
    except requests.exceptions.ConnectionError:
        print("ERROR: Could not connect to the server. Make sure it is running on port 5000.")

if __name__ == "__main__":
    print("Starting Demo Dry Run Validation...\n")
    
    test_endpoint("Health Check", "GET", "/health")
    
    test_endpoint("Describe Vulnerability", "POST", "/describe", {
        "vulnerability_input": "SQL injection in login page allowing auth bypass"
    })
    
    test_endpoint("Recommend Mitigations", "POST", "/recommend", {
        "vulnerability_description": "The login page is vulnerable to SQL injection, allowing attackers to bypass authentication by passing malicious SQL queries in the username field."
    })
    
    test_endpoint("Generate Report", "POST", "/generate-report", {
        "vulnerabilities": [
            {"title": "SQL Injection", "severity": "Critical"},
            {"title": "XSS in Search", "severity": "Medium"}
        ]
    })
