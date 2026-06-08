"""
GUI 계산기 프로그램
Windows 계산기와 유사한 인터페이스를 제공합니다.
"""
import tkinter as tk
from tkinter import ttk
import math


class Calculator:
	"""계산기 클래스"""
	
	def __init__(self):
		"""계산기 초기화"""
		self.root = tk.Tk()
		self.root.title("계산기")
		self.root.geometry("320x480")
		self.root.resizable(False, False)
		
		# 계산 상태 변수
		self.current_value = "0"
		self.previous_value = ""
		self.operation = ""
		self.reset_display = False
		self.memory = 0
		
		# GUI 구성 요소 생성
		self.create_widgets()
		
	def create_widgets(self):
		"""GUI 구성 요소 생성"""
		# 메인 프레임
		main_frame = ttk.Frame(self.root, padding="10")
		main_frame.grid(row=0, column=0, sticky="nsew")
		
		# 디스플레이
		self.display_var = tk.StringVar(value="0")
		display = ttk.Label(
			main_frame, 
			textvariable=self.display_var,
			font=("Segoe UI", 24, "bold"),
			background="white",
			foreground="black",
			anchor="e",
			relief="sunken",
			padding=(10, 15)
		)
		display.grid(row=0, column=0, columnspan=4, sticky="ew", pady=(0, 10))
		
		# 메모리 버튼들
		memory_frame = ttk.Frame(main_frame)
		memory_frame.grid(row=1, column=0, columnspan=4, sticky="ew", pady=(0, 5))
		
		memory_buttons = [
			("MC", self.memory_clear),
			("MR", self.memory_recall),
			("M+", self.memory_add),
			("M-", self.memory_subtract),
			("MS", self.memory_store),
			("M∨", self.memory_show)
		]
		
		for i, (text, command) in enumerate(memory_buttons):
			btn = ttk.Button(memory_frame, text=text, command=command, width=4)
			btn.grid(row=0, column=i, padx=1)
		
		# 계산기 버튼들
		buttons = [
			# 행 2
			[("%", self.percentage), ("CE", self.clear_entry), ("C", self.clear_all), ("⌫", self.backspace)],
			# 행 3  
			[("¹⁄ₓ", self.reciprocal), ("x²", self.square), ("²√x", self.square_root), ("÷", lambda: self.set_operation("/"))],
			# 행 4
			[("7", lambda: self.number_click("7")), ("8", lambda: self.number_click("8")), ("9", lambda: self.number_click("9")), ("×", lambda: self.set_operation("*"))],
			# 행 5
			[("4", lambda: self.number_click("4")), ("5", lambda: self.number_click("5")), ("6", lambda: self.number_click("6")), ("−", lambda: self.set_operation("-"))],
			# 행 6
			[("1", lambda: self.number_click("1")), ("2", lambda: self.number_click("2")), ("3", lambda: self.number_click("3")), ("+", lambda: self.set_operation("+"))],
			# 행 7
			[("+/−", self.toggle_sign), ("0", lambda: self.number_click("0")), (".", self.decimal_point), ("=", self.calculate)]
		]
		
		# 버튼 생성 및 배치
		for row_idx, row in enumerate(buttons, start=2):
			for col_idx, (text, command) in enumerate(row):
				btn = ttk.Button(
					main_frame, 
					text=text, 
					command=command,
					width=6
				)
				btn.grid(row=row_idx, column=col_idx, padx=2, pady=2, sticky="nsew")
		
		# 그리드 가중치 설정
		for i in range(4):
			main_frame.columnconfigure(i, weight=1)
		for i in range(8):
			main_frame.rowconfigure(i, weight=1)
			
	def update_display(self):
		"""디스플레이 업데이트"""
		if len(self.current_value) > 15:
			# 숫자가 너무 길면 과학적 표기법 사용
			try:
				value = float(self.current_value)
				self.display_var.set(f"{value:.6e}")
			except:
				self.display_var.set("오류")
		else:
			self.display_var.set(self.current_value)
	
	def number_click(self, number):
		"""숫자 버튼 클릭 처리"""
		if self.reset_display:
			self.current_value = ""
			self.reset_display = False
			
		if self.current_value == "0":
			self.current_value = number
		else:
			self.current_value += number
			
		self.update_display()
	
	def decimal_point(self):
		"""소수점 처리"""
		if self.reset_display:
			self.current_value = "0"
			self.reset_display = False
			
		if "." not in self.current_value:
			self.current_value += "."
			self.update_display()
	
	def clear_all(self):
		"""전체 지우기 (C)"""
		self.current_value = "0"
		self.previous_value = ""
		self.operation = ""
		self.reset_display = False
		self.update_display()
	
	def clear_entry(self):
		"""현재 입력 지우기 (CE)"""
		self.current_value = "0"
		self.update_display()
	
	def backspace(self):
		"""백스페이스"""
		if len(self.current_value) > 1:
			self.current_value = self.current_value[:-1]
		else:
			self.current_value = "0"
		self.update_display()
	
	def set_operation(self, op):
		"""연산자 설정"""
		if self.operation and not self.reset_display:
			self.calculate()
		
		self.previous_value = self.current_value
		self.operation = op
		self.reset_display = True
	
	def calculate(self):
		"""계산 실행"""
		if not self.operation or not self.previous_value:
			return
			
		try:
			prev = float(self.previous_value)
			current = float(self.current_value)
			
			if self.operation == "+":
				result = prev + current
			elif self.operation == "-":
				result = prev - current
			elif self.operation == "*":
				result = prev * current
			elif self.operation == "/":
				if current == 0:
					self.current_value = "0으로 나눌 수 없음"
					self.update_display()
					return
				result = prev / current
			
			# 결과 처리
			if result == int(result):
				self.current_value = str(int(result))
			else:
				self.current_value = str(result)
				
		except Exception as e:
			self.current_value = "오류"
			
		self.operation = ""
		self.previous_value = ""
		self.reset_display = True
		self.update_display()
	
	def percentage(self):
		"""퍼센트 계산"""
		try:
			value = float(self.current_value) / 100
			self.current_value = str(value)
			self.update_display()
			self.reset_display = True
		except:
			self.current_value = "오류"
			self.update_display()
	
	def square(self):
		"""제곱"""
		try:
			value = float(self.current_value) ** 2
			self.current_value = str(value)
			self.update_display()
			self.reset_display = True
		except:
			self.current_value = "오류"
			self.update_display()
	
	def square_root(self):
		"""제곱근"""
		try:
			value = float(self.current_value)
			if value < 0:
				self.current_value = "잘못된 입력"
			else:
				result = math.sqrt(value)
				self.current_value = str(result)
			self.update_display()
			self.reset_display = True
		except:
			self.current_value = "오류"
			self.update_display()
	
	def reciprocal(self):
		"""역수 (1/x)"""
		try:
			value = float(self.current_value)
			if value == 0:
				self.current_value = "0으로 나눌 수 없음"
			else:
				result = 1 / value
				self.current_value = str(result)
			self.update_display()
			self.reset_display = True
		except:
			self.current_value = "오류"
			self.update_display()
	
	def toggle_sign(self):
		"""부호 변경 (+/-)"""
		try:
			if self.current_value != "0":
				if self.current_value.startswith("-"):
					self.current_value = self.current_value[1:]
				else:
					self.current_value = "-" + self.current_value
				self.update_display()
		except:
			pass
	
	# 메모리 기능들
	def memory_clear(self):
		"""메모리 지우기 (MC)"""
		self.memory = 0
	
	def memory_recall(self):
		"""메모리 불러오기 (MR)"""
		self.current_value = str(self.memory)
		self.update_display()
		self.reset_display = True
	
	def memory_add(self):
		"""메모리에 더하기 (M+)"""
		try:
			self.memory += float(self.current_value)
		except:
			pass
	
	def memory_subtract(self):
		"""메모리에서 빼기 (M-)"""
		try:
			self.memory -= float(self.current_value)
		except:
			pass
	
	def memory_store(self):
		"""메모리에 저장 (MS)"""
		try:
			self.memory = float(self.current_value)
		except:
			pass
	
	def memory_show(self):
		"""메모리 표시 (M∨)"""
		# 현재 메모리 값을 임시로 표시
		current_display = self.current_value
		self.current_value = f"M={self.memory}"
		self.update_display()
		# 1초 후 원래 값으로 복원
		self.root.after(1000, lambda: [
			setattr(self, 'current_value', current_display),
			self.update_display()
		])
	
	def run(self):
		"""계산기 실행"""
		self.root.mainloop()


if __name__ == "__main__":
	calculator = Calculator()
	calculator.run()
