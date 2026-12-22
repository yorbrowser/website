#!/usr/bin/env python3
"""indexnow.py: tells Bing, and the engines that share with it, which pages are new. Run it once the site is deployed."""
import json, re, urllib.request

SITE, KEY = "https://yorbrowser.com", "b2c0c619af7b29a869c80b8d99787cee"
read = lambda u: urllib.request.urlopen(u, timeout=20).read().decode()
assert read(f"{SITE}/{KEY}.txt").strip() == KEY
urls = re.findall("<loc>(.*?)</loc>", read(f"{SITE}/sitemap.xml"))
body = json.dumps({"host": "yorbrowser.com", "key": KEY, "keyLocation": f"{SITE}/{KEY}.txt", "urlList": urls}).encode()
answer = urllib.request.urlopen(urllib.request.Request("https://api.indexnow.org/indexnow", body, {"Content-Type": "application/json; charset=utf-8"}), timeout=30)
print(answer.status, len(urls), "pages")
