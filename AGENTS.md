# 회식 메뉴 투표 시스템 Agent Instructions

> **생성일**: 2026-04-21 | **브랜치**: main
> AI coding agent가 이 레포지토리에서 작업할 때 따라야 하는 핵심 가이드라인입니다.
> 하위 디렉토리별 상세 가이드는 각 디렉토리의 `AGENTS.md`를 참조하세요.

---

## 프로젝트 개요

**회식 메뉴 투표 시스템**은 익명의 참여자들이 회식 이벤트별로 메뉴 후보를 제안하고 투표하여 최종 메뉴를 선정하는 FastAPI 기반 백엔드 시스템입니다.

- **Event** — 회식 이벤트 생성 및 조회
- **Menu** — 이벤트별 메뉴 후보 제안 및 조회
- **Vote** — 이벤트별 메뉴 투표
- **Results** — 이벤트별 투표 결과 집계

---

## 프로젝트 구조

```
copilot_ahnlab/
├── app/                    # FastAPI 앱 코어
│   ├── main.py             # 앱 인스턴스 및 라우터 등록
│   ├── api/                # FastAPI Routers (프레젠테이션)
│   ├── service/            # 비즈니스 로직
│   ├── repository/         # SQLite ORM 접근
│   ├── models/             # SQLAlchemy ORM 테이블 정의
│   └── schemas/            # Pydantic DTO
├── test/                   # pytest 통합 테스트
│   └── conftest.py         # DB 초기화 fixture
├── requirements.txt        # Python 의존성
├── pyproject.toml          # 프로젝트 메타데이터
└── .github/                # Copilot 설정 및 프로젝트 문서
```

### 주요 진입점 (Entry Points)

| 파일/함수 | 역할 |
|-----------|------|
| `app/main.py` → FastAPI 앱 인스턴스 | 서버 시작점, 라우터 등록 |
| `app/api/events.py` → `POST /api/events` | 이벤트 생성 |
| `app/api/events.py` → `GET /api/events` | 이벤트 목록 조회 |
| `app/api/events.py` → `POST /api/events/{event_id}/menus` | 메뉴 후보 제안 |
| `app/api/events.py` → `POST /api/events/{event_id}/votes` | 메뉴 투표 |
| `app/api/events.py` → `GET /api/events/{event_id}/results` | 투표 결과 조회 |
| `app/models/database.py` → `SessionLocal` | DB 세션 팩토리 |
| `test/conftest.py` → fixture | 테스트 DB 초기화 |

---

## 빌드 명령어

### 필수 환경
- **Python 3.x** — 런타임
- **pip** — 패키지 관리
- **가상환경**: `.venv` (프로젝트 루트)

```bash
# 가상환경 생성 및 활성화
python -m venv .venv
source .venv/bin/activate           # Linux/macOS
.\.venv\Scripts\Activate.ps1        # Windows PowerShell

# 의존성 설치
pip install -r requirements.txt

# 개발 서버 실행
uvicorn app.main:app --reload

# 테스트 실행
pytest -q

# Lint 검사
ruff check .

# 타입 체크
mypy app/
```

**산출물**: 실행 서버 (`http://localhost:8000`), Swagger UI (`/docs`)

---

## 개발 워크플로우

### 새로운 기능/수정 작업 절차

1. **탐색**: 관련 계층 파일 확인 (api → service → repository → models/schemas 순서)
2. **테스트 먼저**: 실패하는 테스트 작성 (Red 단계, Given-When-Then 패턴)
3. **구현**: 최소한의 코드로 테스트 통과 (Green 단계)
4. **리팩토링**: 중복 제거, 코드 정리 (Refactor 단계)
5. **검증**: `pytest -q` + `ruff check .` 실행
6. **커밋**: `.github/commit-message.style.md` 형식 준수

### 새로운 도메인 기능 추가 시 순서
1. `app/schemas/` — Pydantic DTO 정의
2. `app/models/` — SQLAlchemy ORM 모델 추가
3. `app/repository/` — CRUD 메서드 구현
4. `app/service/` — 비즈니스 로직 구현
5. `app/api/events.py` — 라우터 엔드포인트 추가
6. `test/` — 통합 테스트 추가 (반드시 1번 전에 작성)

### 빌드/테스트 워크플로우
```
코드 수정 후 → pytest -q (전체 테스트) → ruff check . (Lint) → 커밋
```

---

## 코드 스타일 가이드라인

**스타일**: PEP 8 준수, **탭(Tab) 들여쓰기** (스페이스 금지)

### 명명 규칙

| 항목 | 규칙 | 예시 |
|------|------|------|
| 변수/함수 | `snake_case` | `event_id`, `get_menus()` |
| 클래스 | `PascalCase` | `EventService`, `VoteRepository` |
| 상수 | `UPPER_SNAKE_CASE` | `DATABASE_URL` |
| 파일 | `snake_case.py` | `event_service.py` |

### 에러 처리 패턴
```python
from fastapi import HTTPException

def get_event_or_404(event_id: int) -> Event:
	"""이벤트를 조회하고 없으면 404를 반환한다."""
	event = event_repository.find(event_id)
	if not event:
		raise HTTPException(status_code=404, detail="Event not found")
	return event
```

### 금지 함수 및 대체 함수

| 금지 | 대체 |
|------|------|
| raw SQL 문자열 | SQLAlchemy ORM 파라미터 바인딩 |
| 계층 역방향 import | 계층 설계 재검토 |

---

## 고위험 영역 (High-Risk Areas)

| 파일/모듈 | 위험 요소 | 필수 확인 사항 |
|-----------|----------|--------------|
| `app/models/database.py` | DB 세션 누수 | `yield` 패턴으로 세션 반드시 해제 |
| `app/repository/vote_repository.py` | 중복 투표 허용 | 중복 투표 방지 로직 검증 |
| `app/api/events.py` | 잘못된 event_id/menu_id | 존재 여부 검증 후 처리 |
| `app/schemas/` | 입력 검증 누락 | Pydantic Field 제약 조건 확인 |

### 절대 하면 안 되는 것
- raw SQL 문자열 사용 (SQL Injection 위험)
- SQLAlchemy 세션을 `finally` 없이 사용
- `__init__.py` 없는 Python 패키지 생성
- 계층 역방향 의존성 (예: `repository`에서 `api` import)
- 에러 응답에 내부 스택트레이스 포함

---

## 커밋 메시지 스타일

```
<type>(<scope>): <subject>  ← 50자 이내, 한글 권장

[변경 동기]    변경 이유를 간결하게
[해결 방법]    실제 변경 내용
[관련 파일]    수정된 파일 목록
[테스트 결과]  pytest -q 결과
```

| Type | Scope |
|------|-------|
| `feat` / `fix` / `test` / `refactor` / `docs` / `chore` | `event` / `menu` / `vote` / `result` / `infra` / `test` |

---

## Pull Request 가이드라인

> **중요**: 모든 Pull Request는 **`main`** 브랜치를 대상으로 합니다.

1. **테스트**: 전체 테스트 통과 확인 (`pytest -q`)
2. **스타일**: `ruff check .` 통과
3. **TDD 준수**: 새 기능에 테스트 코드 선행 작성
4. **계층 의존성**: 역방향 의존성 없음 확인

### 커밋 전 체크리스트

- [ ] `pytest -q` — 전체 테스트 통과
- [ ] `ruff check .` — Lint 경고 없음
- [ ] 새 폴더에 `__init__.py` 존재
- [ ] 타입 힌트 및 docstring 작성
- [ ] 커밋 메시지 형식 준수

### 코드 리뷰 체크리스트

- [ ] 계층 의존 방향 준수
- [ ] TDD 여부 (테스트 선행)
- [ ] 보안 코딩 기준 준수
- [ ] 중복 코드 없음

---

## 프로젝트 문서 참조

| 문서 | 설명 | 경로 |
|------|------|------|
| `API_REFERENCE.md` | API 및 인터페이스 레퍼런스 | `.github/docs/API_REFERENCE.md` |
| `ARCHITECTURE.md` | 아키텍처 개요 (계층 구조, Mermaid 다이어그램) | `.github/docs/ARCHITECTURE.md` |
| `BUILD_AND_DEPLOY.md` | 빌드, 테스트, 배포 명령어 | `.github/docs/BUILD_AND_DEPLOY.md` |
| `CODING_GUIDELINES.md` | 통합 코딩 가이드라인 | `.github/docs/CODING_GUIDELINES.md` |
| `CONTRIBUTING.md` | 기여 가이드 (브랜치 규칙, 커밋, PR) | `.github/docs/CONTRIBUTING.md` |
| `DIRECTORY_STRUCTURE.md` | 소스 코드 디렉토리 구조 | `.github/docs/DIRECTORY_STRUCTURE.md` |
| `ONBOARDING.md` | 신규 개발자 온보딩 가이드 | `.github/docs/ONBOARDING.md` |
| `PROJECT_OVERVIEW.md` | 프로젝트 개요 | `.github/docs/PROJECT_OVERVIEW.md` |
| `SECURITY_GUIDELINES.md` | 보안 가이드라인 (OWASP, 입력 검증) | `.github/docs/SECURITY_GUIDELINES.md` |

---

*이 파일은 `/init-ahnlab` 프롬프트에 의해 자동 생성되었습니다.*
