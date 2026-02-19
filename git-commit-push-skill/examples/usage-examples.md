# Git Commit & Push Skill 사용 예제

## 예제 1: 기본 사용 (자동 커밋 메시지)

세션에서 로그인 기능을 구현한 후:

**입력**:
```
/gp
```

**Claude 분석 결과**:
```
git status:
  M src/auth/login.ts
  M src/components/LoginForm.tsx
  A src/hooks/useAuth.ts

git diff: (변경 내용 분석)
```

**승인 프롬프트**:
```
다음 메시지로 commit & push 할까요?

`feat(auth): 로그인 기능 구현`

변경 파일 3개: src/auth/login.ts, src/components/LoginForm.tsx, src/hooks/useAuth.ts
  [진행] [메시지 수정] [취소]
```

**사용자 선택**: 진행

**예상 출력**:
```
✅ Commit & Push 완료!

📝 feat(auth): 로그인 기능 구현
📁 변경 파일: 3개
🔗 브랜치: feature/login
```

## 예제 2: 힌트 메시지 사용

**입력**:
```
/gp "버그 수정"
```

**승인 프롬프트**:
```
다음 메시지로 commit & push 할까요?

`fix(api): 사용자 조회 API null 체크 누락 수정`

변경 파일 1개: src/api/users.ts
  [진행] [메시지 수정] [취소]
```

## 예제 3: 커밋 메시지 수정

**입력**:
```
/gp
```

**승인 프롬프트**:
```
다음 메시지로 commit & push 할까요?

`refactor(utils): 유틸 함수 정리`

변경 파일 2개: src/utils/format.ts, src/utils/validate.ts
  [진행] [메시지 수정] [취소]
```

**사용자 선택**: 메시지 수정 → "refactor(utils): 날짜 포맷 유틸 분리"

**예상 출력**:
```
✅ Commit & Push 완료!

📝 refactor(utils): 날짜 포맷 유틸 분리
📁 변경 파일: 2개
🔗 브랜치: main
```

## 예제 4: 변경사항 없음

**입력**:
```
/gp
```

**예상 출력**:
```
ℹ️ 커밋할 변경사항이 없습니다.
```

## 예제 5: 민감 파일 감지

**입력**:
```
/gp
```

**경고 출력**:
```
⚠️ 민감 파일이 감지되었습니다:
  - .env
  - config/credentials.json

이 파일들은 커밋에서 제외됩니다.
```

이후 나머지 파일에 대해 정상적으로 승인 프롬프트가 표시됩니다.

## 예제 6: main 브랜치 push 시 추가 확인

**입력**:
```
/gp
```

**추가 확인**:
```
⚠️ main 브랜치에 직접 push합니다. 계속할까요?
  [진행] [취소]
```

## 예제 7: 커밋 취소

**입력**:
```
/gp
```

**승인 프롬프트**:
```
다음 메시지로 commit & push 할까요?

`chore: 패키지 업데이트`

변경 파일 2개: package.json, package-lock.json
  [진행] [메시지 수정] [취소]
```

**사용자 선택**: 취소

**예상 출력**:
```
⏹️ 커밋이 취소되었습니다.
```
