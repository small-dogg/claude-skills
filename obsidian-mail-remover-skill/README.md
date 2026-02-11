# Mail Remover Skill

POP3 메일 서버의 메일을 스캔하여 옵시디언에 분류하고, 체크한 메일을 일괄 삭제하는 Claude skill입니다.

## 주요 기능

- **메일 스캔**: 4단계로 분류 (스팸/광고, 알림/자동발송, 뉴스레터/구독, 개인/업무)
- **선택 삭제**: 옵시디언에서 체크한 항목만 API로 일괄 삭제
- **재스캔 지원**: 이전 스캔 이후 새 메일만 추가 스캔
- **이력 보존**: 삭제된 항목은 취소선으로 표시

## 빠른 시작

### 커맨드

| 커맨드 | 설명 |
|--------|------|
| `/mail-remover scan` | 메일 스캔 및 4단계 분류 |
| `/mail-remover delete` | 옵시디언에서 체크한 메일 삭제 |

### 사용 흐름

1. `/mail-remover scan` 실행 → 옵시디언에 분류 결과 저장
2. 옵시디언에서 삭제할 메일을 `[x]`로 체크
3. `/mail-remover delete` 실행 → 체크된 메일 삭제

## 전제 조건

- POP3 연동 메일 앱이 `localhost:8888`에서 실행 중
- 옵시디언 MCP 서버 연결 설정 완료

## API 서버

| Method | Path | 설명 |
|--------|------|------|
| GET | `/api/mail/servers` | 서버 목록 |
| GET | `/api/mail/{server}/messages?page=0&size=20&sort=desc` | 메일 목록 (sort=asc\|desc) |
| DELETE | `/api/mail/{server}/messages` | 메일 삭제 |

## 저장 구조

```
Obsidian Vault/
└── mails/
    └── 2026-02-11/
        ├── scan-result.md     # 분류별 체크리스트
        └── .state.md          # 마지막 스캔 상태
```

## 분류 기준

| 등급 | 아이콘 | 대상 |
|------|--------|------|
| 삭제 강력 권장 | 🔴 | 스팸, 광고, 대출, 당첨 |
| 삭제 권장 | 🟠 | 시스템 알림, 자동 발송, 인증 코드 |
| 삭제 검토 | 🟡 | 뉴스레터, 구독, 정기 발송 |
| 보존 권장 | 🟢 | 개인 메일, 업무 메일 |

## 설치 방법

### 1. Skill 파일 복사

```bash
cp -r obsidian-mail-remover-skill /path/to/skills/user/
```

### 2. 옵시디언 MCP 서버 연결

Claude가 옵시디언에 접근할 수 있도록 MCP 서버가 설정되어 있어야 합니다.

### 3. 메일 서버 실행 확인

```bash
curl -s http://localhost:8888/api/mail/servers
```

### 4. Claude 재시작

skill을 인식하도록 Claude를 재시작합니다.

## 필요 MCP 도구

| 도구 | 용도 |
|------|------|
| `obsidian_append_content` | 파일 생성 |
| `obsidian_get_file_contents` | 파일 읽기 |
| `obsidian_delete_file` | 파일 삭제 |
| `obsidian_list_files_in_dir` | 디렉토리 조회 |

## 문제 해결

### 메일 서버에 연결할 수 없어요
> `localhost:8888`에서 메일 앱이 실행 중인지 확인하세요.

### 스캔 결과가 없다고 나와요
> `/mail-remover scan`을 먼저 실행하세요.

### 체크했는데 삭제가 안 돼요
> 이미 취소선이 적용된 항목은 재삭제되지 않습니다. 새로 체크한 항목만 삭제됩니다.

## 라이센스

이 skill은 개인적 용도로 자유롭게 사용 가능합니다.
