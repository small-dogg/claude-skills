---
name: obsidian-todo
description: 옵시디언 볼트 기반 할일 관리 스킬입니다. 할일 생성, 조회, 완료, 삭제를 지원하며, 날짜별 폴더로 구조화하여 저장합니다.
---

# Obsidian Todo Manager

옵시디언 볼트의 `todos/` 디렉토리에 할일을 관리하는 skill입니다.

## 주요 기능

1. **할일 생성**: 제목, 마감일, 중요도를 입력받아 할일 파일 생성
2. **할일 조회**: 오늘 날짜 기준 할일 목록 표시
3. **할일 완료**: 번호로 할일을 완료 처리
4. **할일 삭제**: 번호로 할일을 삭제
5. **summary.md 자동 갱신**: 매 변경 시 중요도별 체크리스트 재생성

## 사용 방법

사용자가 다음과 같이 요청할 때 이 skill이 트리거됩니다:

- `/todo "할일 제목"` - 할일 생성
- `/todos` - 오늘의 할일 목록 조회
- `/todo complete {번호}` - 할일 완료 처리
- `/todo delete {번호}` - 할일 삭제

## 저장 구조

```
Obsidian Vault/
└── todos/
    ├── 2026-02-09/
    │   ├── summary.md          # 중요도별 체크리스트
    │   ├── 1-보고서-작성.md
    │   └── 2-회의-준비.md
    └── 2026-02-10/
        ├── summary.md
        └── 1-코드-리뷰.md
```

- 폴더 기준: **생성일** (`todos/{현재날짜}/`)
- 마감일(`due_date`)은 frontmatter 메타데이터로 저장
- `todos/` 디렉토리가 없으면 자동 생성 (`obsidian_append_content`가 중간 경로 자동 생성)

## 번호(ID) 체계

- **날짜별 순차 번호** (1부터 시작)
- `max(기존 ID) + 1`로 할당 (삭제된 번호 재사용하지 않음)
- 사용자는 `#1`, `#2` 등 짧은 번호로 할일 식별

## 워크플로우

### 1. `/todo "할일 제목"` - 할일 생성

대화형 프롬프트로 마감일과 중요도를 입력받습니다.

**단계:**

1. 사용자 입력에서 제목을 파싱합니다.

2. `AskUserQuestion` 도구로 마감일과 중요도를 **대화형으로** 입력받습니다:

```
AskUserQuestion을 사용하여 다음 2가지를 질문합니다:

질문 1 - 마감일:
  header: "마감일"
  question: "할일의 마감일을 선택해주세요."
  options:
    - label: "오늘"
      description: "오늘 안에 완료"
    - label: "내일"
      description: "내일까지 완료"
    - label: "이번 주"
      description: "이번 주 내 완료"
    - label: "직접 입력"
      description: "YYYY-MM-DD 형식으로 직접 입력"

질문 2 - 중요도:
  header: "중요도"
  question: "할일의 중요도를 선택해주세요. (1: 낮음 ~ 5: 높음)"
  options:
    - label: "5 - 매우 높음"
      description: "최우선 처리 필요"
    - label: "4 - 높음"
      description: "빠른 시일 내 처리"
    - label: "3 - 보통 (Recommended)"
      description: "일반적인 할일"
    - label: "2 - 낮음"
      description: "여유 있을 때 처리"
```

3. 오늘 날짜 폴더의 기존 파일을 확인하여 다음 ID를 계산합니다:

```python
# MCP 도구 사용
files = obsidian_list_files_in_dir("todos/{today}/")
# 파일명에서 ID 추출: "1-보고서-작성.md" -> 1
next_id = max(기존_ids) + 1  # 파일이 없으면 1
```

4. 파일명을 생성합니다:

```python
# 제목에서 특수문자 제거, 공백을 하이픈으로 변환
filename = f"{next_id}-{sanitized_title}.md"
# 예: "1-보고서-작성.md"
```

5. 할일 파일 내용을 생성합니다:

```markdown
---
id: 1
title: "보고서 작성"
priority: 5
due_date: 2026-02-09
status: pending
created_at: 2026-02-09T10:30:00
completed_at: null
---

# 보고서 작성

- **번호**: #1
- **중요도**: ⭐⭐⭐⭐⭐ (5/5)
- **마감일**: 2026-02-09
- **상태**: 대기중
- **생성일**: 2026-02-09 10:30
```

6. `obsidian_append_content` 도구로 파일을 저장합니다:

```python
obsidian_append_content(
    filepath=f"todos/{today}/{filename}",
    content=todo_content
)
```

7. summary.md를 재생성합니다 (아래 "summary.md 재생성" 섹션 참조).

8. 완료 메시지를 출력합니다:

```
✅ 할일이 생성되었습니다!

📋 #1 보고서 작성
⭐ 중요도: ⭐⭐⭐⭐⭐ (5/5)
📅 마감일: 2026-02-09
💾 저장 위치: todos/2026-02-09/1-보고서-작성.md
```

### 2. `/todos` - 오늘의 할일 조회

오늘 날짜 기준으로 할일 목록을 조회합니다.

**단계:**

1. 오늘 날짜 폴더를 확인합니다:

```python
today = datetime.now().strftime('%Y-%m-%d')
files = obsidian_list_files_in_dir(f"todos/{today}/")
```

2. 파일이 없으면 안내 메시지를 출력합니다:

```
📭 오늘의 할일이 없습니다.
'/todo "할일 제목"' 으로 새 할일을 추가하세요.
```

3. 각 할일 파일을 읽어서 frontmatter를 파싱합니다 (summary.md 제외):

```python
for file in files:
    if file == 'summary.md':
        continue
    content = obsidian_read_file(f"todos/{today}/{file}")
    # frontmatter에서 id, title, priority, due_date, status 추출
```

4. 중요도 내림차순으로 정렬하여 출력합니다:

```
📋 2026-02-09 할일 목록

총 3개 | 완료 1개 | 남은 할일 2개
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⭐⭐⭐⭐⭐ 우선순위 5
  ✅ #1 보고서 작성 (마감: 2026-02-09)
  ⬜ #4 이메일 보내기 (마감: 2026-02-09)

⭐⭐⭐⭐ 우선순위 4
  ⬜ #2 회의 준비 (마감: 2026-02-10)
```

### 3. `/todo complete {번호}` - 할일 완료

번호로 할일을 완료 처리합니다.

**단계:**

1. 오늘 폴더에서 해당 번호의 할일 파일을 찾습니다:

```python
files = obsidian_list_files_in_dir(f"todos/{today}/")
# 파일명 패턴: "{번호}-{제목}.md"
target_file = None
for f in files:
    if f.startswith(f"{번호}-"):
        target_file = f
        break
```

2. 파일을 찾지 못한 경우 에러를 출력합니다:

```
❌ #{번호}번 할일을 찾을 수 없습니다.
'/todos' 로 현재 할일 목록을 확인하세요.
```

3. 파일을 읽어서 상태를 확인합니다:

```python
content = obsidian_read_file(f"todos/{today}/{target_file}")
# frontmatter 파싱
if status == 'completed':
    # "이미 완료된 할일입니다" 안내
```

4. status를 `completed`로 변경하고, `completed_at`을 현재 시간으로 설정합니다.

5. 기존 파일을 삭제하고 새로 생성합니다:

```python
obsidian_delete_file(f"todos/{today}/{target_file}")
obsidian_append_content(
    filepath=f"todos/{today}/{target_file}",
    content=updated_content
)
```

6. summary.md를 재생성합니다.

7. 완료 메시지를 출력합니다:

```
✅ #{번호} {제목} 할일을 완료했습니다!
```

### 4. `/todo delete {번호}` - 할일 삭제

번호로 할일을 삭제합니다.

**단계:**

1. 오늘 폴더에서 해당 번호의 할일 파일을 찾습니다 (complete와 동일 방식).

2. 파일을 찾지 못한 경우 에러를 출력합니다:

```
❌ #{번호}번 할일을 찾을 수 없습니다.
'/todos' 로 현재 할일 목록을 확인하세요.
```

3. `obsidian_delete_file`로 파일을 삭제합니다:

```python
obsidian_delete_file(f"todos/{today}/{target_file}")
```

4. summary.md를 재생성합니다.

5. 완료 메시지를 출력합니다:

```
🗑️ #{번호} {제목} 할일을 삭제했습니다.
```

## summary.md 재생성

할일이 생성/완료/삭제될 때마다 summary.md를 **전체 재생성**합니다.

**단계:**

1. 오늘 폴더의 모든 할일 파일을 읽습니다 (summary.md 제외).

2. 각 파일의 frontmatter를 파싱하여 할일 목록을 구성합니다.

3. summary.md 내용을 생성합니다:

```markdown
# 2026-02-09 할일 요약

> 총 3개 | 완료 1개 | 남은 할일 2개

---

## ⭐⭐⭐⭐⭐ 우선순위 5
- [x] #1 보고서 작성 (마감: 2026-02-09) ✅
- [ ] #4 이메일 보내기 (마감: 2026-02-09)

## ⭐⭐⭐⭐ 우선순위 4
- [ ] #2 회의 준비 (마감: 2026-02-10)

---

*마지막 업데이트: 2026-02-09 15:30*
```

4. 기존 summary.md가 있으면 삭제 후 재생성합니다:

```python
# 기존 summary 삭제 (없어도 에러 무시)
obsidian_delete_file(f"todos/{today}/summary.md")
# 새 summary 생성
obsidian_append_content(
    filepath=f"todos/{today}/summary.md",
    content=summary_content
)
```

5. 할일이 0개면 summary.md를 생성하지 않습니다.

## 에러 처리

### 할일 없음
```
📭 오늘의 할일이 없습니다.
'/todo "할일 제목"' 으로 새 할일을 추가하세요.
```

### 잘못된 번호
```
❌ #{번호}번 할일을 찾을 수 없습니다.
'/todos' 로 현재 할일 목록을 확인하세요.
```

### 이미 완료된 할일
```
ℹ️ #{번호} {제목}은(는) 이미 완료된 할일입니다.
```

### 중요도 범위 벗어남
AskUserQuestion의 선택지로 제한하므로 범위 벗어남이 발생하지 않습니다.
직접 입력 시 1~5 범위 검증 후 재입력 요청합니다.

### 옵시디언 연결 실패
```
⚠️ 옵시디언에 연결할 수 없습니다.
MCP 서버 설정을 확인해주세요.
```

## MCP 도구 사용

| 작업 | 사용 도구 |
|------|-----------|
| 파일 생성 | `obsidian_append_content` |
| 파일 읽기 | `obsidian_read_file` |
| 파일 삭제 | `obsidian_delete_file` |
| 디렉토리 조회 | `obsidian_list_files_in_dir` |
| summary.md 갱신 | `obsidian_delete_file` + `obsidian_append_content` |

## 주의사항

1. **날짜 기준**: 모든 조회/조작은 **오늘 날짜** 폴더 기준입니다.
2. **ID 유일성**: 삭제된 ID는 재사용하지 않습니다.
3. **summary.md**: 수동 편집하지 마세요. 매 변경 시 자동 재생성됩니다.
4. **파일명 규칙**: `{ID}-{sanitized-title}.md` 형식입니다.
