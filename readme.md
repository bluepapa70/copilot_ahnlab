# 회식 메뉴 투표 API

- **기능**: 회식 메뉴 투표 이벤트를 생성하고 관리
- **스택**: FastAPI · SQLite
- **목표**: AI 시대의 개발 문화를 체험하고 GitHub Copilot을 활용하여 실제 실무에 바로 적용하기

## 구현된 기능

현재 구현된 API:

1. **POST /api/events** - 새로운 회식 이벤트 생성
2. **GET /api/events** - 생성된 모든 회식 이벤트 목록 조회

## 설치 및 실행

### 1. 의존성 설치

```bash
pip install -r requirements.txt
```

### 2. 서버 실행

```bash
uvicorn app.main:app --reload --port 8000
```

### 3. API 테스트

서버가 실행되면 다음 URL들에서 API를 테스트할 수 있습니다:

- API 문서: http://localhost:8000/docs
- 대체 API 문서: http://localhost:8000/redoc
- 헬스 체크: http://localhost:8000/

### 4. 테스트 실행

```bash
# 정적 분석
ruff check .
python -m mypy app/

# 테스트 실행
python -m pytest test/ -v
```

## API 사용 예제

### 이벤트 생성

```bash
curl -X POST "http://localhost:8000/api/events" \
     -H "Content-Type: application/json" \
     -d '{"name": "2025년 7월 회식"}'
```

응답:
```json
{
  "event_id": 1,
  "name": "2025년 7월 회식"
}
```

### 이벤트 목록 조회

```bash
curl -X GET "http://localhost:8000/api/events"
```

응답:
```json
[
  {
    "event_id": 1,
    "name": "2025년 7월 회식"
  }
]
```

## 프로젝트 구조

```
app/
├── api/           # FastAPI 라우터 (프레젠테이션 계층)
├── service/       # 비즈니스 로직 (애플리케이션 계층)
├── repository/    # 데이터베이스 접근 (데이터 계층)
├── models/        # SQLAlchemy ORM 모델 (도메인 계층)
├── schemas/       # Pydantic 스키마 (데이터 전송 객체)
└── main.py        # FastAPI 애플리케이션 진입점
test/              # 테스트 파일
```

## 개발 방식

- **TDD (Test-Driven Development)** 적용
- **Layered Architecture** 구조
- **타입 힌트** 및 **정적 분석** 사용
- **PEP 8** 코딩 스타일 준수