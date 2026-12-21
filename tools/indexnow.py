#!/usr/bin/env python3
"""Tell Bing, Yandex, Seznam, Naver and other IndexNow engines that the site's pages changed.

Reads the live sitemap.xml and POSTs its URLs to https://api.indexnow.org/indexnow.
The key file <KEY>.txt sits at the site root (the key is public by design).

Usage: python3 tools/indexnow.py [host]   (default: protocolized.reality.design; run after publishing)
"""
import json
import sys
import urllib.request
import xml.etree.ElementTree as ET

KEY = "3270cca7e9ed6df965bbdca2cbdec689"
host = sys.argv[1] if len(sys.argv) > 1 else "protocolized.reality.design"
ua = {"User-Agent": "indexnow-submit/1.0"}

with urllib.request.urlopen(urllib.request.Request(f"https://{host}/sitemap.xml", headers=ua), timeout=30) as r:
    root = ET.fromstring(r.read())
urls = [e.text.strip() for e in root.iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc") if e.text]
body = json.dumps({"host": host, "key": KEY, "keyLocation": f"https://{host}/{KEY}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, method="POST",
                             headers={**ua, "Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        status = r.status
except urllib.error.HTTPError as e:
    status = e.code
print(f"IndexNow: HTTP {status}, {len(urls)} URL(s) sent")
sys.exit(0 if status in (200, 202) else 1)
