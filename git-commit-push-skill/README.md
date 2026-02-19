# Git Commit & Push Skill

세션에서 작업한 내용을 기반으로 git add, commit, push를 한번에 수행하는 Claude skill입니다.

## 주요 기능

- **자동 커밋 메시지 생성**: 대화 컨텍스트 + 변경 파일 분석으로 Conventional Commits 형식 메시지 자동 생성
- **사용자 승인**: commit & push 전 메시지 확인/수정 가능
- **민감 파일 보호**: .env, credentials 등 자동 감지 및 경고
- **안전한 push**: force push 금지, main/master 보호

## 빠른 시작

### 커맨드

| 커맨드 | 설명 |
|--------|------|
| `/gp` | 대화 컨텍스트 기반 자동 커밋 메시지로 commit & push |
| `/gp "힌트"` | 힌트를 참고하여 커밋 메시지 생성 후 commit & push |

### 사용 예시

개발 세션에서 작업 완료 후:

```
/gp
```

Claude가 변경사항을 분석하여 커밋 메시지를 제안합니다:

```
다음 메시지로 commit & push 할까요?

`feat(auth): 소셜 로그인 추가`

변경 파일 5개: src/auth/social.ts, src/components/LoginButton.tsx, ...
  [진행] [메시지 수정] [취소]
```

승인하면:

```
✅ Commit & Push 완료!

📝 feat(auth): 소셜 로그인 추가
📁 변경 파일: 5개
🔗 브랜치: feature/social-login
```

## 설치 방법

### 1. Skill 파일 복사

```bash
# skills 디렉토리에 복사
cp -r git-commit-push-skill ~/.claude/skills/gp

# 또는 심볼릭 링크
ln -s $(pwd)/git-commit-push-skill/SKILL.md ~/.claude/skills/gp/SKILL.md
```

### 2. Claude 재시작

skill을 인식하도록 Claude를 재시작합니다.

## Conventional Commits 형식

이 스킬은 다음 형식으로 커밋 메시지를 생성합니다:

```
type(scope): description

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>
```

| type | 설명 |
|------|------|
| `feat` | 새 기능 추가 |
| `fix` | 버그 수정 |
| `docs` | 문서 변경 |
| `style` | 코드 포맷팅 (기능 변경 없음) |
| `refactor` | 리팩토링 |
| `test` | 테스트 추가/수정 |
| `chore` | 빌드, 설정 등 기타 변경 |

## 안전장치

| 보호 항목 | 동작 |
|-----------|------|
| 민감 파일 (.env, credentials) | 감지 시 경고 후 커밋에서 제외 |
| force push | 절대 금지 |
| main/master push | 추가 확인 요청 |
| pre-commit hook 실패 | 수정 후 새 커밋 생성 (amend 금지) |

## 문제 해결

### 변경사항이 없다고 나와요
> 작업 디렉토리에 git 변경사항이 있는지 `git status`로 확인하세요.

### push가 실패해요
> remote 설정을 확인하세요. `git remote -v`로 원격 저장소 URL을 확인할 수 있습니다.

### 커밋 메시지를 바꾸고 싶어요
> 승인 단계에서 "메시지 수정"을 선택하면 직접 입력할 수 있습니다.

## 라이센스

이 skill은 개인적 용도로 자유롭게 사용 가능합니다.
