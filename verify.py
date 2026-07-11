import urllib.request
import urllib.parse
import json
import time

BASE_URL = "http://127.0.0.1:5000"

def post_request(url, data):
    data_encoded = urllib.parse.urlencode(data).encode('utf-8')
    req = urllib.request.Request(url, data=data_encoded, method='POST')
    try:
        with urllib.request.urlopen(req) as response:
            return response.read().decode('utf-8'), response.geturl(), response.status
    except urllib.error.HTTPError as e:
        return e.read().decode('utf-8'), e.url, e.code

def get_request(url):
    try:
        with urllib.request.urlopen(url) as response:
            return response.read().decode('utf-8'), response.status
    except urllib.error.HTTPError as e:
        return e.read().decode('utf-8'), e.code

def test_standard_flow():
    print("Testing Standard Flow...")
    data = {
        "budget": 200,
        "region": "north",
        "diet_type": "vegetarian",
        "goal": "weight_loss",
        "medical_conditions": "none"
    }
    
    text, url, status = post_request(f"{BASE_URL}/generate", data)
    
    if status == 200 and "AI-Generated" in text:
        print("PASS: Standard plan generated and verified.")
        return True
    else:
        print(f"FAIL: Standard flow failed. Status: {status}")
        return False

def test_medical_flow():
    print("\nTesting Medical Flow...")
    data = {
        "budget": 200,
        "region": "south",
        "diet_type": "vegetarian",
        "goal": "maintenance",
        "medical_conditions": "diabetes"
    }
    
    # 1. Generate Plan
    text, url, status = post_request(f"{BASE_URL}/generate", data)
    
    if "Pending Review" not in text:
        print("FAIL: Medical plan not flagged for review.")
        return False
    
    # Extract Plan ID from URL
    plan_id = url.split('/')[-1]
    print(f"Generated Plan ID: {plan_id}")
    
    # 2. Nutritionist Review
    print("Simulating Nutritionist Review...")
    review_data = {
        "notes": "Approved. Reduce rice.",
        "action": "approve"
    }
    text, url, status = post_request(f"{BASE_URL}/review/{plan_id}", review_data)
    
    if status == 200:
        print("Review submitted.")
    else:
        print(f"FAIL: Review submission failed. Status: {status}")
        return False
        
    # 3. Verify Status Change
    text, status = get_request(f"{BASE_URL}/plan/{plan_id}")
    if "Nutritionist Verified" in text:
        print("PASS: Plan status updated to Nutritionist Verified.")
        return True
    else:
        print("FAIL: Plan status did not update.")
        return False

if __name__ == "__main__":
    # Wait for server to start
    time.sleep(2)
    try:
        s1 = test_standard_flow()
        s2 = test_medical_flow()
        
        if s1 and s2:
            print("\nALL TESTS PASSED")
        else:
            print("\nSOME TESTS FAILED")
    except Exception as e:
        print(f"\nERROR: {e}")
