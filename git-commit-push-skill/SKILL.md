---
name: gp
description: Git commit & push. 세션 대화 컨텍스트를 기반으로 conventional commit 메시지를 자동 생성하여 add, commit, push를 수행합니다.
argument-hint: (선택) 커밋 메시지 힌트
---

# Git Commit & Push

세션에서 작업한 내용을 기반으로 git add, commit, push를 한번에 수행합니다.

## 사용법

- /gp → 대화 컨텍스트 기반 자동 커밋 메시지 생성 후 commit & push
- /gp "메시지 힌트" → 힌트를 참고하여 커밋 메시지 생성 후 commit & push

사용자의 입력: $ARGUMENTS

## 워크플로우

### 단계 1: 변경사항 확인

다음 git 명령들을 **병렬로** 실행합니다:
- `git status` (untracked 및 변경 파일 확인)
- `git diff` (unstaged 변경사항)
- `git diff --cached` (staged 변경사항)
- `git log --oneline -5` (최근 커밋 스타일 참고)

변경사항이 없으면 중단: ℹ️ 커밋할 변경사항이 없습니다.

### 단계 2: 커밋 메시지 생성

**대화 컨텍스트**와 **변경된 파일 내용**을 종합하여 Conventional Commits 메시지를 생성합니다.

규칙:
- 형식: `type(scope): description`
- type: feat, fix, docs, style, refactor, test, chore
- scope: 변경된 주요 모듈/디렉토리 (선택)
- description: 한국어 허용, 변경 내용을 간결하게 요약
- $ARGUMENTS가 있으면 힌트로 활용
- .env, credentials 등 민감 파일은 제외 경고

### 단계 3: 사용자 승인

AskUserQuestion으로 생성된 커밋 메시지를 확인받습니다:

header: "커밋"
question: "다음 메시지로 commit & push 할까요?\n\n`{생성된 커밋 메시지}`\n\n변경 파일 {N}개: {파일 목록 요약}"
options:
  - label: "진행 (Recommended)", description: "위 메시지로 commit & push 실행"
  - label: "메시지 수정", description: "커밋 메시지를 직접 입력"
  - label: "취소", description: "커밋하지 않음"

- "진행" → 단계 4로
- "메시지 수정" → 사용자가 입력한 메시지로 단계 4 진행
- "취소" → 중단: ⏹️ 커밋이 취소되었습니다.

### 단계 4: Git Add, Commit, Push

순차적으로 실행합니다:

1. `git add .`
2. `git commit` (HEREDOC 형식으로 메시지 전달, Co-Authored-By 포함)
3. `git push` (upstream 미설정 시 `git push -u origin {current-branch}`)

커밋 메시지 형식:
```
{type}({scope}): {description}

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>
```

### 단계 5: 결과 보고

성공 시:
```
✅ Commit & Push 완료!

📝 {커밋 메시지}
📁 변경 파일: {N}개
🔗 브랜치: {branch}
```

실패 시 에러 내용을 표시하고 해결 방법을 안내합니다.

## 주의사항

- .env, .credentials, secrets 등 민감 파일 감지 시 경고 후 제외
- pre-commit hook 실패 시 수정 후 새 커밋 생성 (amend 금지)
- force push 절대 금지
- main/master 브랜치 push 시 추가 확인
