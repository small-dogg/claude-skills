# Obsidian Article Scraper Skill

웹 아티클을 옵시디언 볼트에 자동으로 스크랩하고 정리하는 Claude skill입니다.

## 🎯 주요 기능

- ✅ **URL 기반 스크랩**: 아티클 URL만 제공하면 자동으로 내용 추출
- 🌏 **자동 번역**: 영문/일문/중문 → 한국어 자동 번역
- 📝 **스마트 요약**: AI 기반 핵심 내용 요약
- 🏷️ **메타데이터 자동 생성**: 제목, 저자, 날짜, 태그 자동 추출
- 📁 **구조화된 저장**: 플랫폼별 디렉토리 자동 분류

## 🚀 빠른 시작

### 기본 사용법

```
/scrap https://medium.com/@author/article-title
```

또는 자연어로:

```
이 아티클을 옵시디언에 저장해줘: https://example.com/article
```

### 지원 플랫폼

- **블로그**: Medium, Dev.to, Substack, Velog, Brunch, Tistory
- **기술 블로그**: 
  - 해외: Netflix, Meta, Google, AWS, LINE
  - 국내: 우아한형제들, Kakao, 컬리, 뱅크샐러드, Drama&Company
- **기타**: 대부분의 블로그 플랫폼 지원

## 📂 디렉토리 구조

```
Obsidian Vault/
└── articles/
    ├── medium/              # Medium 아티클
    ├── tistory/             # Tistory 블로그
    │   └── blog-name/       # 블로그별 하위 폴더
    ├── tech-blogs/          # 기술 블로그
    │   ├── netflix/
    │   ├── meta/
    │   ├── woowahan/
    │   └── kakao/
    ├── velog/               # Velog 포스트
    ├── dev-to/              # Dev.to 아티클
    └── other/               # 기타 소스
```

## 📄 생성되는 파일 형식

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
original_language: en
translated: true
scraped_at: 2024-02-08T10:30:00
---

# 아티클 제목

## 📝 요약

[AI 생성 요약 2-3 문단]

## 📄 본문 (번역)

[번역된 전체 내용]

---

## 🔗 원문 링크

[아티클 보기](https://example.com/article)
```

## 🔧 설치 방법

### 1. Skill 파일 복사

이 skill을 사용하려면 Claude Desktop의 skills 디렉토리에 복사하세요:

```bash
# macOS/Linux
cp -r obsidian-scrap-skill /path/to/skills/user/

# Windows
xcopy obsidian-scrap-skill C:\path\to\skills\user\ /E /I
```

### 2. 옵시디언 MCP 서버 연결

Claude가 옵시디언에 접근할 수 있도록 MCP 서버가 설정되어 있어야 합니다.

### 3. Claude 재시작

skill을 인식하도록 Claude Desktop을 재시작합니다.

## 💡 사용 예제

### 예제 1: 단일 아티클 스크랩

```
/scrap https://netflixtechblog.com/full-cycle-developers-at-netflix
```

**결과**:
- `articles/tech-blogs/netflix/2024-01-15-full-cycle-developers.md` 생성
- 영문 → 한국어 번역
- 핵심 내용 요약 포함

### 예제 2: 한국어 기술 블로그

```
이 글 저장해줘: https://techblog.woowahan.com/2711/
```

**결과**:
- `articles/tech-blogs/woowahan/2023-11-20-마이크로서비스.md` 생성
- 이미 한국어이므로 번역 스킵
- 메타데이터와 요약 자동 생성

### 예제 3: 일괄 스크랩

```
다음 아티클들을 모두 스크랩해줘:
- https://medium.com/@author/article-1
- https://dev.to/author/article-2
- https://velog.io/@author/article-3
```

**결과**: 3개 아티클이 각각 적절한 디렉토리에 저장됨

## 🎨 커스터마이징

### 플랫폼 추가

`scripts/platform_detector.py`를 수정하여 새로운 플랫폼 지원 추가:

```python
# 새 플랫폼 추가 예시
if 'newplatform.com' in domain:
    return {
        'platform': 'New Platform',
        'directory': 'articles/new-platform',
        'type': 'blog'
    }
```

### 템플릿 수정

`SKILL.md`의 "Obsidian 파일 생성" 섹션에서 마크다운 템플릿 수정 가능

## ⚠️ 주의사항

1. **저작권**: 스크랩한 콘텐츠는 개인적 학습/참고 용도로만 사용
2. **페이월**: 유료 콘텐츠는 스크랩되지 않을 수 있음
3. **로봇 정책**: 웹사이트의 robots.txt 준수
4. **속도 제한**: 동일 사이트에 과도한 요청 방지

## 🐛 문제 해결

### 아티클이 제대로 추출되지 않아요

→ 일부 복잡한 레이아웃은 완벽하게 파싱되지 않을 수 있습니다. 
   수동으로 내용을 복사해서 "이 내용을 정리해줘"라고 요청하세요.

### 번역이 이상해요

→ 기술 용어나 특수한 맥락은 번역이 부정확할 수 있습니다. 
   원문과 함께 저장되므로 필요시 원문을 참고하세요.

### 이미지가 저장되지 않아요

→ 현재 버전은 이미지 URL만 링크로 포함됩니다. 
   향후 버전에서 이미지 다운로드 기능이 추가될 예정입니다.

## 🔮 향후 개발 계획

- [ ] 이미지 다운로드 및 로컬 저장
- [ ] PDF 변환 옵션
- [ ] 시리즈 아티클 자동 감지 및 연결
- [ ] 관련 아티클 자동 링크
- [ ] 하이라이트/북마크 추출
- [ ] 읽기 시간 자동 계산
- [ ] 태그 자동 추천

## 📝 라이센스

이 skill은 개인적 용도로 자유롭게 사용 가능합니다.

## 🤝 기여

개선 아이디어나 버그 리포트는 환영합니다!

---

Made with ❤️ for Obsidian users
