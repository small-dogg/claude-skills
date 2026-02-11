#!/usr/bin/env python3
"""
메일 분류 및 scan-result 생성을 위한 유틸리티 함수들
- 4단계 분류 (삭제 강력 권장 / 삭제 권장 / 삭제 검토 / 보존 권장)
- scan-result.md 생성
- frontmatter 파싱
- .state.md 관리
"""

import re
from datetime import datetime


# ── 분류 패턴 정의 ──

RED_PATTERNS = {
    'subject': [
        r'\[광고\]', r'\[AD\]', r'광고', r'AD[:\s]',
        r'특가', r'세일', r'SALE', r'무료', r'FREE',
        r'수신거부', r'unsubscribe.*click',
        r'할인', r'쿠폰', r'coupon', r'discount',
        r'당첨', r'축하', r'congratulation',
        r'대출', r'loan', r'투자', r'invest',
    ],
    'sender': [
        r'spam', r'promo', r'marketing', r'ads@', r'adv@',
        r'bulk', r'mass[-_]?mail',
    ],
}

ORANGE_PATTERNS = {
    'subject': [
        r'notification', r'알림', r'alert',
        r'자동\s?발송', r'automated', r'auto[-_]?generated',
        r'시스템\s?메시지', r'system\s?message',
        r'인증\s?코드', r'verification\s?code',
        r'비밀번호\s?재설정', r'password\s?reset',
    ],
    'sender': [
        r'no[-_]?reply', r'noreply', r'do[-_]?not[-_]?reply',
        r'notification', r'alert', r'system',
        r'mailer[-_]?daemon',
    ],
}

YELLOW_PATTERNS = {
    'subject': [
        r'newsletter', r'뉴스레터', r'구독',
        r'weekly', r'주간', r'월간', r'monthly',
        r'digest', r'roundup', r'업데이트',
        r'소식', r'정기', r'발행',
    ],
    'sender': [
        r'newsletter', r'news@', r'digest',
        r'subscribe', r'weekly', r'update',
    ],
}


def classify_mail(subject: str, sender: str) -> str:
    """
    메일 제목과 발신자를 기반으로 4단계 분류를 수행합니다.

    Returns:
        str: 'red' | 'orange' | 'yellow' | 'green'
    """
    subj_lower = subject.lower()
    sender_lower = sender.lower()

    # 🔴 삭제 강력 권장
    for p in RED_PATTERNS['subject']:
        if re.search(p, subj_lower, re.IGNORECASE):
            return 'red'
    for p in RED_PATTERNS['sender']:
        if re.search(p, sender_lower, re.IGNORECASE):
            return 'red'

    # 🟠 삭제 권장
    for p in ORANGE_PATTERNS['subject']:
        if re.search(p, subj_lower, re.IGNORECASE):
            return 'orange'
    for p in ORANGE_PATTERNS['sender']:
        if re.search(p, sender_lower, re.IGNORECASE):
            return 'orange'

    # 🟡 삭제 검토
    for p in YELLOW_PATTERNS['subject']:
        if re.search(p, subj_lower, re.IGNORECASE):
            return 'yellow'
    for p in YELLOW_PATTERNS['sender']:
        if re.search(p, sender_lower, re.IGNORECASE):
            return 'yellow'

    # 🟢 보존 권장
    return 'green'


CATEGORY_LABELS = {
    'red':    ('🔴', '삭제 강력 권장 (스팸/광고)'),
    'orange': ('🟠', '삭제 권장 (알림/자동발송)'),
    'yellow': ('🟡', '삭제 검토 (뉴스레터/구독)'),
    'green':  ('🟢', '보존 권장 (개인/업무)'),
    'ai':     ('🤖', 'AI 추천 삭제'),
}

CATEGORY_ORDER = ['red', 'orange', 'yellow', 'ai', 'green']


def format_mail_date(date_str: str) -> str:
    """날짜 문자열을 YYYY-MM-DD 형식으로 정리합니다."""
    if not date_str:
        return 'unknown'
    # 이미 YYYY-MM-DD면 그대로
    if re.match(r'^\d{4}-\d{2}-\d{2}$', date_str):
        return date_str
    # ISO 형식에서 날짜만 추출
    match = re.match(r'(\d{4}-\d{2}-\d{2})', date_str)
    if match:
        return match.group(1)
    return date_str


def generate_scan_result(
    server_name: str,
    scanned_at: str,
    last_message_id: int,
    total_scanned: int,
    mails: list[dict],
) -> str:
    """
    scan-result.md 마크다운 컨텐츠를 생성합니다.

    Args:
        server_name: 메일 서버 이름
        scanned_at: 스캔 시각 (ISO 형식)
        last_message_id: 가장 최근 메시지 ID
        total_scanned: 총 스캔 메일 수
        mails: [{messageId, subject, sender, date, category}, ...]

    Returns:
        str: scan-result.md 전체 내용
    """
    today = scanned_at[:10]

    content = f"""---
server: {server_name}
scanned_at: {scanned_at}
last_message_id: {last_message_id}
total_scanned: {total_scanned}
---

# Mail Scan - {today}

> Server: {server_name} | 스캔: {total_scanned}건

---
"""

    # 카테고리별 분류
    categorized = {cat: [] for cat in CATEGORY_ORDER}
    for mail in mails:
        cat = mail.get('category', 'green')
        categorized[cat].append(mail)

    for cat in CATEGORY_ORDER:
        items = categorized[cat]
        emoji, label = CATEGORY_LABELS[cat]
        content += f"\n## {emoji} {label}\n"
        if not items:
            content += "_해당 없음_\n"
        else:
            for m in items:
                mid = m['messageId']
                subj = m['subject']
                sender = m['sender']
                date = format_mail_date(m.get('date', ''))
                reason = m.get('ai_reason', '')
                reason_tag = f" `{reason}`" if reason else ""
                content += f"- [ ] `#{mid}` **{subj}** - {sender} ({date}){reason_tag}\n"

    content += f"\n---\n*마지막 업데이트: {scanned_at[:16].replace('T', ' ')}*\n"
    return content


def generate_state_content(server_name: str, last_message_id: int, updated_at: str) -> str:
    """
    .state.md 컨텐츠를 생성합니다.
    """
    return f"""---
server: {server_name}
last_message_id: {last_message_id}
updated_at: {updated_at}
---
"""


def parse_frontmatter(content: str) -> dict:
    """마크다운 파일의 frontmatter를 파싱합니다."""
    fm = {}
    match = re.match(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
    if not match:
        return fm

    for line in match.group(1).strip().split('\n'):
        if ':' in line:
            key, value = line.split(':', 1)
            key = key.strip()
            value = value.strip().strip('"')
            if re.match(r'^\d+$', value):
                value = int(value)
            elif value == 'null':
                value = None
            fm[key] = value

    return fm


def extract_checked_message_ids(content: str) -> list[int]:
    """
    scan-result.md에서 체크된 항목([x])의 messageId를 추출합니다.

    Returns:
        list[int]: 체크된 메시지 ID 목록
    """
    ids = []
    for match in re.finditer(r'- \[x\]\s*`#(\d+)`', content, re.IGNORECASE):
        ids.append(int(match.group(1)))
    return ids


def apply_strikethrough(content: str, deleted_ids: list[int]) -> str:
    """
    삭제 완료된 항목에 취소선을 적용합니다.
    - [x] `#142` **제목** → - [x] ~~`#142` **제목**~~ ✅ 삭제됨
    """
    for mid in deleted_ids:
        pattern = rf'(- \[x\]\s*)`#({mid})`\s*\*\*(.+?)\*\*\s*-\s*(.+?)(\n)'
        replacement = rf'- [x] ~~`#{mid}` **\3** - \4~~ ✅ 삭제됨\5'
        content = re.sub(pattern, replacement, content)
    return content


def merge_new_mails_into_scan_result(existing_content: str, new_mails: list[dict], new_last_id: int, scanned_at: str) -> str:
    """
    기존 scan-result.md에 새로운 메일을 추가합니다 (재스캔 시).

    Args:
        existing_content: 기존 scan-result.md 내용
        new_mails: 새로 스캔된 메일 목록
        new_last_id: 새 last_message_id
        scanned_at: 스캔 시각

    Returns:
        str: 업데이트된 scan-result.md 내용
    """
    # frontmatter 업데이트
    fm = parse_frontmatter(existing_content)
    old_total = fm.get('total_scanned', 0)
    if isinstance(old_total, str):
        old_total = int(old_total)
    new_total = old_total + len(new_mails)

    # frontmatter 교체
    content = re.sub(
        r'last_message_id: \d+',
        f'last_message_id: {new_last_id}',
        existing_content,
    )
    content = re.sub(
        r'total_scanned: \d+',
        f'total_scanned: {new_total}',
        content,
    )
    content = re.sub(
        r'scanned_at: .+',
        f'scanned_at: {scanned_at}',
        content,
        count=1,
    )

    # 각 카테고리 섹션에 새 메일 추가
    for cat in CATEGORY_ORDER:
        emoji, label = CATEGORY_LABELS[cat]
        section_header = f"## {emoji} {label}"
        cat_mails = [m for m in new_mails if m.get('category') == cat]
        if not cat_mails:
            continue

        new_lines = ""
        for m in cat_mails:
            mid = m['messageId']
            subj = m['subject']
            sender = m['sender']
            date = format_mail_date(m.get('date', ''))
            reason = m.get('ai_reason', '')
            reason_tag = f" `{reason}`" if reason else ""
            new_lines += f"- [ ] `#{mid}` **{subj}** - {sender} ({date}){reason_tag}\n"

        # "_해당 없음_" 이 있으면 교체, 아니면 섹션 끝에 추가
        no_items = f"{section_header}\n_해당 없음_\n"
        if no_items in content:
            content = content.replace(no_items, f"{section_header}\n{new_lines}")
        else:
            # 섹션 헤더 다음의 기존 항목들 뒤에 추가
            idx = content.find(section_header)
            if idx != -1:
                # 다음 섹션 또는 --- 까지 찾기
                after_header = idx + len(section_header) + 1
                next_section = len(content)
                for next_cat in CATEGORY_ORDER:
                    next_emoji, next_label = CATEGORY_LABELS[next_cat]
                    next_header = f"## {next_emoji} {next_label}"
                    next_idx = content.find(next_header, after_header)
                    if next_idx != -1 and next_idx < next_section:
                        next_section = next_idx

                next_divider = content.find('\n---\n', after_header)
                if next_divider != -1 and next_divider < next_section:
                    next_section = next_divider

                content = content[:next_section] + new_lines + content[next_section:]

    # 마지막 업데이트 시간 갱신
    content = re.sub(
        r'\*마지막 업데이트: .+\*',
        f'*마지막 업데이트: {scanned_at[:16].replace("T", " ")}*',
        content,
    )

    return content


if __name__ == '__main__':
    # 분류 테스트
    print("=== classify_mail ===")
    print(classify_mail("[광고] 특가 세일!", "promo@shop.com"))  # red
    print(classify_mail("배송 완료 알림", "no-reply@delivery.com"))  # orange
    print(classify_mail("주간 뉴스레터 #52", "news@tech.com"))  # yellow
    print(classify_mail("프로젝트 미팅 일정", "colleague@company.com"))  # green

    # extract_checked_message_ids 테스트
    print("\n=== extract_checked_message_ids ===")
    test = "- [x] `#142` **test** - a@b.com\n- [ ] `#143` **test2** - c@d.com\n- [x] `#145` **test3** - e@f.com"
    print(extract_checked_message_ids(test))  # [142, 145]

    # generate_scan_result 테스트 (AI 추천 포함)
    print("\n=== generate_scan_result ===")
    mails = [
        {'messageId': 142, 'subject': '[광고] 특가 세일!', 'sender': 'sender@spam.com', 'date': '2026-02-10', 'category': 'red'},
        {'messageId': 145, 'subject': '배송 완료 알림', 'sender': 'no-reply@delivery.com', 'date': '2026-02-11', 'category': 'orange'},
        {'messageId': 150, 'subject': '포인트 적립 안내', 'sender': 'reward@service.com', 'date': '2026-02-11', 'category': 'ai', 'ai_reason': '마케팅'},
        {'messageId': 148, 'subject': '프로젝트 미팅 일정', 'sender': 'colleague@company.com', 'date': '2026-02-11', 'category': 'green'},
    ]
    result = generate_scan_result("my-server", "2026-02-11T10:30:00", 150, 150, mails)
    print(result[:500])
