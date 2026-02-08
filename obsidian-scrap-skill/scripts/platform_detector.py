#!/usr/bin/env python3
"""
URL에서 플랫폼을 감지하고 적절한 디렉토리 경로를 반환하는 유틸리티
"""

from urllib.parse import urlparse
import re

def detect_platform(url: str) -> dict:
    """
    URL에서 플랫폼 정보를 추출합니다.
    
    Args:
        url: 스크랩할 아티클 URL
        
    Returns:
        dict: {
            'platform': 플랫폼 이름,
            'directory': 저장할 디렉토리 경로,
            'type': 플랫폼 타입 (blog/tech-blog/news 등)
        }
    """
    parsed = urlparse(url)
    domain = parsed.netloc.lower()
    
    # Medium
    if 'medium.com' in domain or domain.endswith('.medium.com'):
        return {
            'platform': 'Medium',
            'directory': 'articles/medium',
            'type': 'blog'
        }
    
    # Tistory
    if 'tistory.com' in domain:
        blog_name = domain.split('.')[0]
        return {
            'platform': 'Tistory',
            'directory': f'articles/tistory/{blog_name}',
            'type': 'blog'
        }
    
    # 주요 기술 블로그들
    tech_blogs = {
        'engineering.fb.com': ('Meta Engineering', 'meta'),
        'netflixtechblog.com': ('Netflix Tech Blog', 'netflix'),
        'developers.googleblog.com': ('Google Developers', 'google'),
        'aws.amazon.com/blogs': ('AWS Blog', 'aws'),
        'blog.google': ('Google Blog', 'google'),
        'techblog.woowahan.com': ('우아한형제들', 'woowahan'),
        'tech.kakao.com': ('Kakao Tech', 'kakao'),
        'engineering.linecorp.com': ('LINE Engineering', 'line'),
        'blog.dramancompany.com': ('Drama&Company', 'dramancompany'),
        'helloworld.kurly.com': ('컬리 기술 블로그', 'kurly'),
        'blog.banksalad.com': ('뱅크샐러드', 'banksalad'),
    }
    
    for pattern, (name, slug) in tech_blogs.items():
        if pattern in domain or pattern in url:
            return {
                'platform': name,
                'directory': f'articles/tech-blogs/{slug}',
                'type': 'tech-blog'
            }
    
    # Dev.to
    if 'dev.to' in domain:
        return {
            'platform': 'Dev.to',
            'directory': 'articles/dev-to',
            'type': 'blog'
        }
    
    # Substack
    if 'substack.com' in domain:
        return {
            'platform': 'Substack',
            'directory': 'articles/substack',
            'type': 'newsletter'
        }
    
    # Velog
    if 'velog.io' in domain:
        return {
            'platform': 'Velog',
            'directory': 'articles/velog',
            'type': 'blog'
        }
    
    # Brunch
    if 'brunch.co.kr' in domain:
        return {
            'platform': 'Brunch',
            'directory': 'articles/brunch',
            'type': 'blog'
        }
    
    # 기본값 - 도메인 이름 사용
    clean_domain = re.sub(r'^www\.', '', domain)
    clean_domain = re.sub(r'\.[a-z]{2,}$', '', clean_domain)
    
    return {
        'platform': clean_domain.title(),
        'directory': f'articles/other/{clean_domain}',
        'type': 'other'
    }


def detect_language(text: str) -> str:
    """
    텍스트의 주 언어를 감지합니다.
    
    Args:
        text: 분석할 텍스트
        
    Returns:
        str: 'ko' (한국어), 'en' (영어), 'ja' (일본어), 'zh' (중국어), 'other'
    """
    # 한글 비율 체크
    korean_chars = len([c for c in text if '\uac00' <= c <= '\ud7a3'])
    total_chars = len([c for c in text if c.strip()])
    
    if total_chars == 0:
        return 'unknown'
    
    korean_ratio = korean_chars / total_chars
    
    if korean_ratio > 0.3:
        return 'ko'
    
    # 영어, 일본어, 중국어 등은 간단히 체크
    # 실제로는 더 정교한 언어 감지 라이브러리 사용 권장
    
    # 일본어 히라가나/가타카나 체크
    japanese_chars = len([c for c in text if '\u3040' <= c <= '\u30ff'])
    if japanese_chars / total_chars > 0.1:
        return 'ja'
    
    # 중국어 간체/번체 체크
    chinese_chars = len([c for c in text if '\u4e00' <= c <= '\u9fff'])
    if chinese_chars / total_chars > 0.2:
        return 'zh'
    
    # 기본값은 영어로 간주
    return 'en'


def sanitize_filename(title: str, max_length: int = 100) -> str:
    """
    파일명으로 사용할 수 있도록 제목을 정리합니다.
    
    Args:
        title: 원본 제목
        max_length: 최대 길이
        
    Returns:
        str: 정리된 파일명
    """
    # 특수문자 제거 및 공백을 하이픈으로
    safe_title = re.sub(r'[^\w\s-]', '', title)
    safe_title = re.sub(r'[\s_]+', '-', safe_title)
    safe_title = safe_title.strip('-').lower()
    
    # 길이 제한
    if len(safe_title) > max_length:
        safe_title = safe_title[:max_length].rsplit('-', 1)[0]
    
    return safe_title


if __name__ == '__main__':
    # 테스트
    test_urls = [
        'https://medium.com/@author/article-title',
        'https://techblog.woowahan.com/12345',
        'https://myblog.tistory.com/123',
        'https://netflixtechblog.com/some-article',
    ]
    
    for url in test_urls:
        result = detect_platform(url)
        print(f"{url}")
        print(f"  → {result}")
        print()
