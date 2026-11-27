#!/usr/bin/env python3
"""Check a few portable, deterministic properties of a WeChat HTML export."""
import argparse
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []
        self.text = []
        self.comments = []
    def handle_starttag(self, tag, attrs):
        if tag.lower() == 'img':
            self.images.append(dict(attrs).get('src', ''))
    def handle_data(self, data):
        self.text.append(data)
    def handle_comment(self, data):
        self.comments.append(data)

def main():
    parser = argparse.ArgumentParser(description='Check static WeChat HTML export properties.')
    parser.add_argument('html', type=Path)
    args = parser.parse_args()
    try:
        raw = args.html.read_text(encoding='utf-8')
    except (OSError, UnicodeError) as exc:
        print(f'无法读取 HTML: {exc}', file=sys.stderr)
        return 2
    doc = Document()
    doc.feed(raw)
    errors = []
    starts = sum('微信推文正文：从这里开始复制' in s for s in doc.comments)
    ends = sum('微信推文正文：复制到这里结束' in s or '微信推文正文：到这里复制结束' in s for s in doc.comments)
    if starts != 1 or ends != 1:
        errors.append(f'复制边界不完整或重复：开始 {starts}，结束 {ends}')
    for index, src in enumerate(doc.images, 1):
        parsed = urlparse(src)
        if not (src.startswith('data:image/') or parsed.scheme == 'https' and parsed.netloc):
            errors.append(f'图片 {index} 的 src 不是内嵌图片或 HTTPS 地址')
    page_text = ''.join(doc.text)
    for phrase in ('点击原文即可查看报名链接', '以上整理自公开活动信息，时间地点以主办方最终通知为准。'):
        if phrase not in page_text:
            errors.append(f'未找到固定提示：{phrase}')
    print(f'图片: {len(doc.images)}；复制边界: {starts}/{ends}')
    if errors:
        for error in errors:
            print('问题:', error)
        return 1
    print('静态检查通过；仍需核对内容并在公众号编辑器实测。')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
