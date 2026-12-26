"""Writes the latest posts from the blog's RSS feed into README.md."""

import re
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

FEED = "https://mounirdhahri.github.io/rss.xml"
LIMIT = 5

with urllib.request.urlopen(FEED, timeout=30) as response:
    items = ET.fromstring(response.read()).findall("./channel/item")

if not items:
    raise SystemExit("The feed has no posts; leaving the README alone.")

lines = []
for item in items[:LIMIT]:
    date = parsedate_to_datetime(item.findtext("pubDate"))
    lines.append(f"- [{item.findtext('title')}]({item.findtext('link')}) ({date:%b} {date.day}, {date.year})")

readme = Path(__file__).with_name("README.md")
block = "<!-- posts:start -->\n" + "\n".join(lines) + "\n<!-- posts:end -->"
text, count = re.subn(r"<!-- posts:start -->.*?<!-- posts:end -->", lambda _: block, readme.read_text(), flags=re.S)
if count != 1:
    raise SystemExit("README.md needs exactly one posts:start / posts:end pair.")
readme.write_text(text)
