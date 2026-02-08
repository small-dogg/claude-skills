---
name: obsidian-scrap
description: URL로부터 아티클을 스크랩하여 옵시디언에 정리합니다. Medium, Tistory, 기술 블로그 등 다양한 소스를 지원하며, 자동 번역과 요약 기능을 제공합니다.
---

# Obsidian Article Scraper

웹 아티클을 옵시디언 볼트의 `articles/` 디렉토리에 자동으로 스크랩하고 정리하는 skill입니다.

## 주요 기능

1. **URL 기반 아티클 스크랩**: 제공된 URL에서 아티클 내용을 추출
2. **자동 번역**: 영문 또는 다른 언어의 아티클을 한국어로 자동 번역
3. **요약 생성**: 아티클의 핵심 내용을 요약
4. **메타데이터 자동 생성**: 제목, 저자, 날짜, 태그 등 frontmatter 생성
5. **구조화된 저장**: 소스별로 분류하여 저장 (예: `articles/medium/`, `articles/tistory/`)

## 사용 방법

사용자가 다음과 같이 요청할 때 이 skill이 트리거됩니다:

- `/scrap <URL>`
- "이 아티클을 옵시디언에 저장해줘: <URL>"
- "이 블로그 포스트를 스크랩해줘"

## 워크플로우

### 1. URL 분석 및 컨텐츠 추출

먼저 `web_fetch` 도구를 사용하여 URL의 내용을 가져옵니다:

```python
# web_fetch를 사용하여 페이지 내용 가져오기
content = web_fetch(url)
```

### 2. 메타데이터 추출

아티클에서 다음 정보를 추출합니다:

- **제목**: `<title>` 태그, `<h1>` 태그, 또는 메타데이터에서 추출
- **저자**: `<meta name="author">` 또는 아티클 내 저자 정보
- **게시일**: 메타데이터 또는 본문에서 날짜 추출
- **소스 플랫폼**: URL에서 플랫폼 판별 (medium.com, tistory.com 등)
- **태그/카테고리**: 아티클의 카테고리 또는 태그

### 3. 본문 추출 및 정리

- HTML에서 실제 아티클 본문만 추출
- 광고, 내비게이션, 푸터 등 불필요한 요소 제거
- 마크다운 형식으로 변환
- 코드 블록, 이미지, 링크 등 포맷 유지

### 4. 언어 감지 및 번역

```python
# 언어 감지
detected_language = detect_language(content)

# 한국어가 아닌 경우 번역
if detected_language != "ko":
    translated_content = translate_to_korean(content)
    # 원문과 번역본 모두 저장
```

### 5. 요약 생성

아티클의 핵심 내용을 2-3 문단으로 요약합니다:

- 주요 주제와 핵심 아이디어
- 주요 논점이나 결론
- 실용적인 인사이트

### 6. 파일명 생성

안전하고 의미있는 파일명을 생성합니다:

```python
# 예시: "2024-02-08-react-server-components-deep-dive.md"
filename = f"{date}-{sanitized_title}.md"
```

### 7. Obsidian 파일 생성

frontmatter와 본문을 포함한 마크다운 파일을 생성합니다:

```markdown
---
title: "아티클 제목"
author: "저자명"
source: "https://example.com/article"
platform: "Medium"
date: 2024-02-08
tags:
  - technology
  - react
  - programming
original_language: en
translated: true
scraped_at: 2024-02-08T10:30:00
---

# 아티클 제목

## 📝 요약

[여기에 2-3문단 요약]

## 📄 원문 (번역)

[번역된 본문 내용]

---

## 🔗 원문 링크

[아티클 보기](https://example.com/article)
```

### 8. 옵시디언에 저장

`obsidian_append_content` 도구를 사용하여 파일을 저장합니다:

```python
# 소스별 디렉토리에 저장
# 예: articles/medium/2024-02-08-react-server-components.md
filepath = f"articles/{platform}/{filename}"
obsidian_append_content(filepath, full_content)
```

## 플랫폼별 처리

### Medium
- 페이월 감지 및 처리
- 저자 정보와 출판물 추출
- 이미지 캡션 포함

### Tistory
- 블로그 제목과 카테고리 추출
- 한국어 처리 최적화

### 기술 블로그 (예: engineering.com)
- 회사명 추출
- 기술 태그 자동 생성

### GitHub Blog / Jekyll
- 마크다운 frontmatter 파싱
- 코드 블록 스타일 유지

## 에러 처리

### URL 접근 실패
- 사용자에게 명확한 에러 메시지 제공
- 가능한 경우 대안 제시 (archive.org 등)

### 번역 실패
- 원문만 저장하고 사용자에게 알림
- 나중에 재번역 가능하도록 표시

### 옵시디언 저장 실패
- 임시 파일로 저장 후 사용자에게 안내
- 파일 이름 충돌 시 타임스탬프 추가

## 디렉토리 구조

```
Obsidian Vault/
└── articles/
    ├── medium/
    │   └── 2024-02-08-title.md
    ├── tistory/
    │   └── 2024-02-08-title.md
    ├── tech-blogs/
    │   ├── company-name/
    │   │   └── 2024-02-08-title.md
    └── other/
        └── 2024-02-08-title.md
```

## 사용 예시

### 예시 1: Medium 아티클 스크랩

**사용자**: `/scrap https://medium.com/@author/understanding-react-hooks`

**Claude의 동작**:
1. URL 접속 및 내용 추출
2. 제목, 저자, 날짜 파싱
3. 영문 감지 후 한국어로 번역
4. 요약 생성
5. `articles/medium/2024-02-08-understanding-react-hooks.md` 저장
6. 사용자에게 완료 메시지와 파일 경로 제공

### 예시 2: 한국어 기술 블로그

**사용자**: "이 글 저장해줘: https://techblog.woowahan.com/12345"

**Claude의 동작**:
1. URL 접속
2. 우아한형제들 기술 블로그임을 인식
3. 한국어이므로 번역 스킵
4. 요약 생성
5. `articles/tech-blogs/woowahan/2024-02-08-title.md` 저장

## 추가 기능 제안

향후 구현 가능한 기능들:

- **시리즈 감지**: 연속된 아티클을 시리즈로 묶기
- **관련 아티클 연결**: 유사한 주제의 기존 노트와 자동 링크
- **읽기 시간 추정**: 아티클 길이 기반 읽기 시간 계산
- **하이라이트 추출**: 중요한 인용구나 핵심 문장 강조
- **PDF 변환**: 아티클을 PDF로도 저장

## 주의사항

1. **저작권 존중**: 스크랩한 내용은 개인적 용도로만 사용
2. **robots.txt 확인**: 웹사이트의 크롤링 정책 준수
3. **속도 제한**: 동일 사이트에 과도한 요청 방지
4. **개인정보**: 민감한 정보가 포함된 페이지 스크랩 주의

## 기술 스택

- **web_fetch**: URL 내용 가져오기
- **obsidian_append_content**: 옵시디언에 파일 저장
- **obsidian_list_files_in_dir**: 기존 파일 확인
- **언어 감지**: 컨텐츠의 주 언어 파악
- **마크다운 변환**: HTML to Markdown

## 트러블슈팅

### 문제: 페이월로 막힌 아티클
**해결**: 사용자에게 알리고 수동 복사-붙여넣기 안내

### 문제: 이미지가 제대로 저장되지 않음
**해결**: 이미지 URL을 외부 링크로 유지하거나 다운로드 옵션 제공

### 문제: 복잡한 레이아웃의 블로그
**해결**: 주요 컨텐츠 영역만 추출하도록 CSS 셀렉터 개선
