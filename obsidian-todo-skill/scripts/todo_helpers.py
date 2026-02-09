#!/usr/bin/env python3
"""
할일 관리를 위한 유틸리티 함수들
- 제목 sanitize, ID 계산, 마감일 파싱, 컨텐츠 생성
"""

import re
from datetime import datetime, timedelta


def sanitize_title(title: str, max_length: int = 50) -> str:
    """
    할일 제목을 파일명으로 사용할 수 있도록 정리합니다.

    Args:
        title: 원본 제목
        max_length: 최대 길이

    Returns:
        str: 정리된 파일명 (확장자 미포함)
    """
    safe = re.sub(r'[^\w\s-]', '', title)
    safe = re.sub(r'[\s_]+', '-', safe)
    safe = safe.strip('-')

    if len(safe) > max_length:
        safe = safe[:max_length].rsplit('-', 1)[0]

    return safe


def get_next_id(existing_files: list[str]) -> int:
    """
    기존 할일 파일 목록에서 다음 ID를 계산합니다.
    summary.md를 제외하고, frontmatter의 id 값 기준으로 max + 1을 반환합니다.

    Args:
        existing_files: 기존 파일명 리스트 (예: ["1-보고서-작성.md", "summary.md"])

    Returns:
        int: 다음에 사용할 ID (파일이 없으면 1)
    """
    max_id = 0
    for f in existing_files:
        if f == 'summary.md':
            continue
        match = re.match(r'^(\d+)-', f)
        if match:
            file_id = int(match.group(1))
            if file_id > max_id:
                max_id = file_id
    return max_id + 1


def parse_due_date(text: str, today: datetime = None) -> str:
    """
    자연어 날짜 표현을 YYYY-MM-DD 형식으로 변환합니다.

    Args:
        text: "오늘", "내일", "모레", "2026-02-15" 등
        today: 기준 날짜 (기본: 현재)

    Returns:
        str: YYYY-MM-DD 형식 날짜
    """
    if today is None:
        today = datetime.now()

    text = text.strip()

    if text in ('오늘', 'today'):
        return today.strftime('%Y-%m-%d')
    elif text in ('내일', 'tomorrow'):
        return (today + timedelta(days=1)).strftime('%Y-%m-%d')
    elif text in ('모레', '내일모레'):
        return (today + timedelta(days=2)).strftime('%Y-%m-%d')

    # YYYY-MM-DD 형식 직접 입력
    date_match = re.match(r'^\d{4}-\d{2}-\d{2}$', text)
    if date_match:
        return text

    # 기본값: 오늘
    return today.strftime('%Y-%m-%d')


def priority_stars(priority: int) -> str:
    """중요도를 별 이모지로 변환합니다."""
    return '\u2b50' * priority


def generate_todo_content(
    todo_id: int,
    title: str,
    priority: int,
    due_date: str,
    created_at: str,
    status: str = 'pending',
    completed_at: str = 'null',
) -> str:
    """
    개별 할일 파일의 마크다운 컨텐츠를 생성합니다.

    Returns:
        str: frontmatter + body 마크다운 문자열
    """
    status_label = '완료' if status == 'completed' else '대기중'
    stars = priority_stars(priority)

    completed_line = completed_at if completed_at != 'null' else 'null'

    content = f"""---
id: {todo_id}
title: "{title}"
priority: {priority}
due_date: {due_date}
status: {status}
created_at: {created_at}
completed_at: {completed_line}
---

# {title}

- **번호**: #{todo_id}
- **중요도**: {stars} ({priority}/5)
- **마감일**: {due_date}
- **상태**: {status_label}
- **생성일**: {created_at[:16].replace('T', ' ')}"""

    if status == 'completed' and completed_at != 'null':
        content += f"\n- **완료일**: {completed_at[:16].replace('T', ' ')}"

    content += '\n'
    return content


def generate_summary_content(date_str: str, todos: list[dict], updated_at: str) -> str:
    """
    summary.md 컨텐츠를 생성합니다.

    Args:
        date_str: 날짜 문자열 (YYYY-MM-DD)
        todos: 할일 딕셔너리 리스트 [{id, title, priority, due_date, status}, ...]
        updated_at: 마지막 업데이트 시간

    Returns:
        str: summary.md 마크다운 문자열
    """
    total = len(todos)
    completed = sum(1 for t in todos if t['status'] == 'completed')
    remaining = total - completed

    content = f"""# {date_str} 할일 요약

> 총 {total}개 | 완료 {completed}개 | 남은 할일 {remaining}개

---
"""

    # 중요도 내림차순으로 그룹화
    by_priority = {}
    for t in todos:
        p = t['priority']
        if p not in by_priority:
            by_priority[p] = []
        by_priority[p].append(t)

    for priority in sorted(by_priority.keys(), reverse=True):
        stars = priority_stars(priority)
        content += f"\n## {stars} 우선순위 {priority}\n"
        items = sorted(by_priority[priority], key=lambda x: x['id'])
        for t in items:
            checkbox = 'x' if t['status'] == 'completed' else ' '
            done_mark = ' ✅' if t['status'] == 'completed' else ''
            content += f"- [{checkbox}] #{t['id']} {t['title']} (마감: {t['due_date']}){done_mark}\n"

    content += f"\n---\n\n*마지막 업데이트: {updated_at[:16].replace('T', ' ')}*\n"
    return content


def parse_frontmatter(content: str) -> dict:
    """
    마크다운 파일의 frontmatter를 파싱합니다.

    Args:
        content: 파일 전체 내용

    Returns:
        dict: frontmatter 필드 딕셔너리
    """
    fm = {}
    match = re.match(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
    if not match:
        return fm

    for line in match.group(1).strip().split('\n'):
        if ':' in line:
            key, value = line.split(':', 1)
            key = key.strip()
            value = value.strip().strip('"')
            # 숫자 변환
            if re.match(r'^\d+$', value):
                value = int(value)
            elif value == 'null':
                value = None
            fm[key] = value

    return fm


if __name__ == '__main__':
    # 테스트
    print("=== sanitize_title ===")
    print(sanitize_title("보고서 작성!"))
    print(sanitize_title("Meeting @2pm #urgent"))

    print("\n=== get_next_id ===")
    print(get_next_id([]))  # 1
    print(get_next_id(["1-보고서.md", "2-회의.md", "summary.md"]))  # 3

    print("\n=== parse_due_date ===")
    base = datetime(2026, 2, 9)
    print(parse_due_date("오늘", base))  # 2026-02-09
    print(parse_due_date("내일", base))  # 2026-02-10
    print(parse_due_date("2026-03-01", base))  # 2026-03-01
