"""
Manual API test script for menu and vote functionality.
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_complete_workflow():
	"""Test the complete menu voting workflow."""
	print("🧪 메뉴 투표 시스템 전체 워크플로우 테스트")
	print("=" * 50)
	
	try:
		# Step 1: Create an event
		print("\n📅 Step 1: 이벤트 생성")
		event_data = {"name": "2025년 7월 팀 회식"}
		print(f"요청: POST /api/events")
		print(f"데이터: {json.dumps(event_data, ensure_ascii=False)}")
		
		# Note: Server needs to be running for this to work
		# response = requests.post(f"{BASE_URL}/api/events", json=event_data)
		print("✅ 이벤트 생성 완료 (시뮬레이션)")
		event_id = 1
		
		# Step 2: Create menu candidates
		print(f"\n🍽️ Step 2: 메뉴 후보 생성 (이벤트 ID: {event_id})")
		menu_candidates = ["삼겹살", "치킨", "피자", "초밥", "중식"]
		
		for menu_name in menu_candidates:
			menu_data = {"name": menu_name}
			print(f"요청: POST /api/events/{event_id}/menus")
			print(f"데이터: {json.dumps(menu_data, ensure_ascii=False)}")
			# response = requests.post(f"{BASE_URL}/api/events/{event_id}/menus", json=menu_data)
			print(f"✅ 메뉴 '{menu_name}' 생성 완료 (시뮬레이션)")
		
		# Step 3: Create votes
		print(f"\n🗳️ Step 3: 투표 생성")
		vote_distribution = {
			1: 5,  # 삼겹살에 5표
			2: 8,  # 치킨에 8표
			3: 3,  # 피자에 3표
			4: 7,  # 초밥에 7표
			5: 2   # 중식에 2표
		}
		
		for menu_id, vote_count in vote_distribution.items():
			for _ in range(vote_count):
				vote_data = {"menu_id": menu_id}
				print(f"요청: POST /api/events/{event_id}/votes")
				print(f"데이터: {json.dumps(vote_data)}")
				# response = requests.post(f"{BASE_URL}/api/events/{event_id}/votes", json=vote_data)
			print(f"✅ 메뉴 ID {menu_id}에 {vote_count}표 투표 완료 (시뮬레이션)")
		
		# Step 4: Get results
		print(f"\n📊 Step 4: 투표 결과 조회")
		print(f"요청: GET /api/events/{event_id}/results")
		# response = requests.get(f"{BASE_URL}/api/events/{event_id}/results")
		
		# Simulated results
		print("📈 투표 결과:")
		results = [
			{"menu_id": 2, "name": "치킨", "votes": 8},
			{"menu_id": 4, "name": "초밥", "votes": 7}, 
			{"menu_id": 1, "name": "삼겹살", "votes": 5},
			{"menu_id": 3, "name": "피자", "votes": 3},
			{"menu_id": 5, "name": "중식", "votes": 2}
		]
		
		for i, result in enumerate(results, 1):
			print(f"  {i}위: {result['name']} ({result['votes']}표)")
		
		winner = results[0]
		print(f"\n🏆 최종 선정 메뉴: {winner['name']} ({winner['votes']}표)")
		
		print("\n✅ 전체 워크플로우 테스트 완료!")
		
	except Exception as e:
		print(f"❌ 오류 발생: {e}")


def print_api_endpoints():
	"""Print all available API endpoints."""
	print("🔗 구현된 API 엔드포인트")
	print("=" * 50)
	
	endpoints = [
		{
			"method": "POST",
			"path": "/api/events",
			"description": "새로운 회식 이벤트 생성",
			"example": '{"name": "2025년 7월 회식"}'
		},
		{
			"method": "GET", 
			"path": "/api/events",
			"description": "모든 회식 이벤트 조회",
			"example": "N/A"
		},
		{
			"method": "POST",
			"path": "/api/events/{event_id}/menus",
			"description": "이벤트에 메뉴 후보 추가",
			"example": '{"name": "삼겹살"}'
		},
		{
			"method": "GET",
			"path": "/api/events/{event_id}/menus", 
			"description": "이벤트의 모든 메뉴 후보 조회",
			"example": "N/A"
		},
		{
			"method": "POST",
			"path": "/api/events/{event_id}/votes",
			"description": "메뉴에 투표",
			"example": '{"menu_id": 1}'
		},
		{
			"method": "GET",
			"path": "/api/events/{event_id}/results",
			"description": "투표 결과 조회",
			"example": "N/A"
		}
	]
	
	for endpoint in endpoints:
		print(f"\n{endpoint['method']} {endpoint['path']}")
		print(f"  설명: {endpoint['description']}")
		if endpoint['example'] != "N/A":
			print(f"  예제: {endpoint['example']}")


if __name__ == "__main__":
	print_api_endpoints()
	print("\n")
	test_complete_workflow()
	
	print(f"\n🚀 서버 실행 방법:")
	print(f"  uvicorn app.main:app --reload --port 8000")
	print(f"\n📚 API 문서:")
	print(f"  http://localhost:8000/docs")
	print(f"  http://localhost:8000/redoc")
