"""
Simple script to test the API manually.
"""
import requests

BASE_URL = "http://localhost:8000"

def test_api():
	"""Test the Event API endpoints."""
	print("Testing Event API...")
	
	# Test 1: Get empty events list
	print("\n1. Getting empty events list...")
	response = requests.get(f"{BASE_URL}/api/events")
	print(f"Status: {response.status_code}")
	print(f"Response: {response.json()}")
	
	# Test 2: Create first event
	print("\n2. Creating first event...")
	event_data = {"name": "2025년 7월 회식"}
	response = requests.post(f"{BASE_URL}/api/events", json=event_data)
	print(f"Status: {response.status_code}")
	print(f"Response: {response.json()}")
	
	# Test 3: Create second event
	print("\n3. Creating second event...")
	event_data = {"name": "2025년 8월 회식"}
	response = requests.post(f"{BASE_URL}/api/events", json=event_data)
	print(f"Status: {response.status_code}")
	print(f"Response: {response.json()}")
	
	# Test 4: Get all events
	print("\n4. Getting all events...")
	response = requests.get(f"{BASE_URL}/api/events")
	print(f"Status: {response.status_code}")
	print(f"Response: {response.json()}")

if __name__ == "__main__":
	test_api()
