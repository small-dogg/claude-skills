# Obsidian Scrap Skill 사용 예제

## 예제 1: Medium 아티클 스크랩

**입력**:
```
/scrap https://medium.com/@example/understanding-react-hooks
```

**예상 출력**:
```markdown
✅ 아티클을 성공적으로 스크랩했습니다!

📄 **제목**: Understanding React Hooks
👤 **저자**: Example Author
📅 **게시일**: 2024-01-15
🌐 **플랫폼**: Medium
🗣️ **언어**: 영문 → 한국어로 번역됨

💾 **저장 위치**: `articles/medium/2024-01-15-understanding-react-hooks.md`

📝 **요약**:
React Hooks는 함수형 컴포넌트에서 상태와 생명주기 기능을 사용할 수 있게 해주는 기능입니다. 
이 아티클은 useState, useEffect 등 주요 Hook들의 사용법과 실전 팁을 다룹니다...
```

## 예제 2: 한국어 기술 블로그

**입력**:
```
이 글 옵시디언에 저장해줘: https://techblog.woowahan.com/2711/
```

**예상 출력**:
```markdown
✅ 아티클을 성공적으로 스크랩했습니다!

📄 **제목**: 배민 마이크로서비스 아키텍처 구축기
👤 **저자**: 우아한형제들 기술블로그
📅 **게시일**: 2023-11-20
🌐 **플랫폼**: 우아한형제들
🗣️ **언어**: 한국어 (번역 불필요)

💾 **저장 위치**: `articles/tech-blogs/woowahan/2023-11-20-마이크로서비스-아키텍처-구축기.md`

📝 **요약**:
배달의민족의 마이크로서비스 전환 과정과 아키텍처 설계 경험을 공유합니다...
```

## 예제 3: 여러 아티클 일괄 스크랩

**입력**:
```
다음 아티클들을 모두 스크랩해줘:
- https://netflixtechblog.com/scaling-netflix
- https://engineering.fb.com/2024/01/15/data-infrastructure
- https://velog.io/@username/react-query-tutorial
```

**예상 출력**:
```markdown
📥 3개의 아티클을 스크랩합니다...

[1/3] ✅ Scaling Netflix (Netflix Tech Blog)
      → articles/tech-blogs/netflix/2024-01-10-scaling-netflix.md

[2/3] ✅ Building Data Infrastructure at Scale (Meta Engineering)
      → articles/tech-blogs/meta/2024-01-15-building-data-infrastructure.md

[3/3] ✅ React Query 완벽 가이드 (Velog)
      → articles/velog/2024-01-12-react-query-tutorial.md

🎉 모든 아티클 스크랩 완료!
```

## 예제 4: 시리즈 아티클 스크랩

**입력**:
```
/scrap https://dev.to/author/react-patterns-part-1
```

**예상 출력** (시리즈 감지 시):
```markdown
✅ 아티클을 스크랩했습니다!

📚 **시리즈 감지**: "React Design Patterns" (Part 1/5)

다른 파트도 스크랩하시겠습니까?
- Part 2: https://dev.to/author/react-patterns-part-2
- Part 3: https://dev.to/author/react-patterns-part-3
- Part 4: https://dev.to/author/react-patterns-part-4
- Part 5: https://dev.to/author/react-patterns-part-5

💾 **저장 위치**: `articles/dev-to/series-react-patterns/part-1-introduction.md`
```

## 생성된 파일 구조 예시

```
Obsidian Vault/
└── articles/
    ├── medium/
    │   ├── 2024-01-15-understanding-react-hooks.md
    │   └── 2024-02-01-async-await-best-practices.md
    ├── tech-blogs/
    │   ├── woowahan/
    │   │   ├── 2023-11-20-마이크로서비스-아키텍처-구축기.md
    │   │   └── 2024-01-05-kotlin-coroutine-deep-dive.md
    │   ├── netflix/
    │   │   └── 2024-01-10-scaling-netflix.md
    │   └── meta/
    │       └── 2024-01-15-building-data-infrastructure.md
    ├── velog/
    │   └── 2024-01-12-react-query-tutorial.md
    └── dev-to/
        └── series-react-patterns/
            ├── part-1-introduction.md
            ├── part-2-composition.md
            └── part-3-hooks.md
```

## 생성된 마크다운 파일 예시

```markdown
---
title: "Understanding React Hooks"
author: "Example Author"
source: "https://medium.com/@example/understanding-react-hooks"
platform: "Medium"
date: 2024-01-15
tags:
  - react
  - javascript
  - frontend
  - hooks
original_language: en
translated: true
scraped_at: 2024-02-08T10:30:00
reading_time: 8분
---

# Understanding React Hooks

## 📝 요약

React Hooks는 React 16.8에서 도입된 혁신적인 기능으로, 함수형 컴포넌트에서도 상태 관리와 
생명주기 기능을 사용할 수 있게 해줍니다. 이 글에서는 useState, useEffect, useContext 등 
주요 Hook들의 동작 원리와 실전 활용법을 다룹니다.

주요 내용:
- Hook의 기본 개념과 규칙
- useState를 활용한 상태 관리
- useEffect로 사이드 이펙트 처리하기
- Custom Hook 만들기

## 📄 본문 (번역)

### Hook이란?

Hook은 함수형 컴포넌트에서 React의 기능을 "갈고리처럼 걸어서" 사용할 수 있게 해주는 
특별한 함수입니다. 클래스 컴포넌트 없이도 상태값과 여러 React 기능을 사용할 수 있습니다.

### useState Hook

가장 기본적인 Hook인 useState는 컴포넌트에 상태를 추가할 수 있게 해줍니다:

\`\`\`jsx
import { useState } from 'react';

function Counter() {
  const [count, setCount] = useState(0);
  
  return (
    <button onClick={() => setCount(count + 1)}>
      클릭 횟수: {count}
    </button>
  );
}
\`\`\`

[... 본문 계속 ...]

---

## 🔗 추가 정보

**원문**: [Understanding React Hooks](https://medium.com/@example/understanding-react-hooks)

**관련 태그**: #react #javascript #frontend #hooks

**읽기 시간**: 약 8분
```

## 트리거 키워드

다음과 같은 표현들이 이 skill을 활성화합니다:

- `/scrap <URL>`
- "이 아티클을 저장해줘"
- "옵시디언에 스크랩해줘"
- "이 블로그 포스트를 정리해줘"
- "URL을 노트로 만들어줘"
- "웹페이지를 마크다운으로 저장해줘"
