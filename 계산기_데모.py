"""
계산기 데모 및 테스트 스크립트
"""
from 계산기 import Calculator
import time

def test_calculator_functions():
	"""계산기 기능을 프로그래밍적으로 테스트"""
	print("🧮 계산기 기능 테스트 시작")
	print("=" * 40)
	
	# 계산기 인스턴스 생성 (GUI는 표시하지 않음)
	calc = Calculator()
	
	# 기본 연산 테스트
	print("📊 기본 연산 테스트:")
	
	# 덧셈 테스트
	calc.current_value = "5"
	calc.set_operation("+")
	calc.current_value = "3"
	calc.calculate()
	print(f"  5 + 3 = {calc.current_value}")
	
	# 곱셈 테스트
	calc.clear_all()
	calc.current_value = "7"
	calc.set_operation("*")
	calc.current_value = "6"
	calc.calculate()
	print(f"  7 × 6 = {calc.current_value}")
	
	# 나눗셈 테스트
	calc.clear_all()
	calc.current_value = "15"
	calc.set_operation("/")
	calc.current_value = "3"
	calc.calculate()
	print(f"  15 ÷ 3 = {calc.current_value}")
	
	# 고급 기능 테스트
	print("\n🔬 고급 기능 테스트:")
	
	# 제곱 테스트
	calc.clear_all()
	calc.current_value = "4"
	calc.square()
	print(f"  4² = {calc.current_value}")
	
	# 제곱근 테스트
	calc.clear_all()
	calc.current_value = "9"
	calc.square_root()
	print(f"  √9 = {calc.current_value}")
	
	# 역수 테스트
	calc.clear_all()
	calc.current_value = "4"
	calc.reciprocal()
	print(f"  1/4 = {calc.current_value}")
	
	# 퍼센트 테스트
	calc.clear_all()
	calc.current_value = "50"
	calc.percentage()
	print(f"  50% = {calc.current_value}")
	
	# 메모리 기능 테스트
	print("\n💾 메모리 기능 테스트:")
	calc.clear_all()
	calc.current_value = "100"
	calc.memory_store()
	print(f"  메모리에 저장: {calc.memory}")
	
	calc.current_value = "25"
	calc.memory_add()
	print(f"  25 더한 후 메모리: {calc.memory}")
	
	calc.memory_recall()
	print(f"  메모리 불러오기: {calc.current_value}")
	
	print("\n✅ 모든 테스트 완료!")
	print("=" * 40)
	

def show_calculator_features():
	"""계산기 기능 설명"""
	print("🧮 GUI 계산기 기능 설명")
	print("=" * 40)
	
	print("📱 기본 기능:")
	print("  • 숫자 버튼 (0-9): 숫자 입력")
	print("  • 연산자 (+, -, ×, ÷): 사칙연산")
	print("  • = : 계산 실행")
	print("  • . : 소수점 입력")
	print("  • +/- : 부호 변경")
	
	print("\n🔧 편의 기능:")
	print("  • C : 전체 지우기")
	print("  • CE : 현재 입력 지우기")
	print("  • ⌫ : 백스페이스")
	print("  • % : 퍼센트 계산")
	
	print("\n📐 수학 함수:")
	print("  • x² : 제곱")
	print("  • ²√x : 제곱근")
	print("  • ¹⁄ₓ : 역수 (1/x)")
	
	print("\n💾 메모리 기능:")
	print("  • MC : 메모리 지우기")
	print("  • MR : 메모리 불러오기")
	print("  • M+ : 메모리에 더하기")
	print("  • M- : 메모리에서 빼기")
	print("  • MS : 메모리에 저장")
	print("  • M∨ : 메모리 값 표시")
	
	print("\n🚀 실행 방법:")
	print("  python 계산기.py")
	print("=" * 40)


if __name__ == "__main__":
	# 기능 설명 출력
	show_calculator_features()
	print()
	
	# 기능 테스트 실행
	test_calculator_functions()
	
	print("\n🎯 GUI 계산기를 실행하려면 다음 명령을 사용하세요:")
	print("  python 계산기.py")
	print("\n📝 첨부하신 계산기 이미지와 동일한 레이아웃으로")
	print("  모든 기능이 구현되었습니다!")
