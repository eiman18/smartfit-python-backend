"""
Quick API test script to verify all endpoints are working.
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def test_root():
    print("\n=== Testing Root Endpoint ===")
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_bmi():
    print("\n=== Testing BMI Endpoint ===")
    try:
        payload = {
            "height_cm": 175,
            "weight_kg": 70,
            "age": 25,
            "gender": "male"
        }
        response = requests.post(f"{BASE_URL}/bmi/", json=payload)
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_exercise():
    print("\n=== Testing Exercise Endpoint ===")
    try:
        payload = {
            "gender": "male",
            "goal": "lose_weight",
            "bmi_category": "normal"
        }
        response = requests.post(f"{BASE_URL}/exercise/", json=payload)
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_meal():
    print("\n=== Testing Meal Endpoint ===")
    try:
        payload = {
            "gender": "female",
            "goal": "gain_muscle",
            "bmi_category": "normal"
        }
        response = requests.post(f"{BASE_URL}/meal/", json=payload)
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_recommend():
    print("\n=== Testing Recommend Endpoint ===")
    try:
        payload = {
            "gender": "male",
            "goal": "improve_fitness",
            "bmi_category": "overweight"
        }
        response = requests.post(f"{BASE_URL}/recommend/", json=payload)
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_advice():
    print("\n=== Testing Advice Endpoint ===")
    try:
        payload = {
            "topic": "protein intake"
        }
        response = requests.post(f"{BASE_URL}/advice/", json=payload)
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("SmartFit Backend API Tests")
    print("=" * 60)
    
    results = {
        "Root": test_root(),
        "BMI": test_bmi(),
        "Exercise": test_exercise(),
        "Meal": test_meal(),
        "Recommend": test_recommend(),
        "Advice": test_advice()
    }
    
    print("\n" + "=" * 60)
    print("Test Summary:")
    print("=" * 60)
    for endpoint, passed in results.items():
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"{endpoint}: {status}")
    
    total = len(results)
    passed = sum(results.values())
    print(f"\nTotal: {passed}/{total} tests passed")
    print("=" * 60)
