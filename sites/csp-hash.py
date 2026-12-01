#!/usr/bin/env python3
"""Recompute the script hash in sites/index.html's Content-Security-Policy tag.
Run from anywhere after editing the <script> block:  python3 sites/csp-hash.py
"""
import base64, hashlib, pathlib, re

page = pathlib.Path(__file__).with_name('index.html')
html = page.read_text(encoding='utf-8')
body = re.search(r'<script>(.*?)</script>', html, re.S).group(1)
digest = base64.b64encode(hashlib.sha256(body.encode('utf-8')).digest()).decode()
html, count = re.subn(r"script-src 'sha256-[^']*'", "script-src 'sha256-%s'" % digest, html)
assert count == 1, 'CSP tag not found'
page.write_text(html, encoding='utf-8')
print('sha256-' + digest)
