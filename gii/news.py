"""RSS-based news monitor. Headlines are links to original publishers."""
import feedparser
from datetime import datetime, timezone

FEEDS = [
    ("Gold market", "https://news.google.com/rss/search?q=gold+price+market&hl=en-US&gl=US&ceid=US:en"),
    ("Federal Reserve", "https://news.google.com/rss/search?q=Federal+Reserve+interest+rates&hl=en-US&gl=US&ceid=US:en"),
    ("Geopolitics", "https://news.google.com/rss/search?q=geopolitics+gold+safe+haven&hl=en-US&gl=US&ceid=US:en"),
    ("China and India", "https://news.google.com/rss/search?q=China+India+gold+demand&hl=en-US&gl=US&ceid=US:en"),
]

def fetch_news(limit_per_feed=5):
    items = []
    for topic, url in FEEDS:
        try:
            parsed = feedparser.parse(url)
            for entry in parsed.entries[:limit_per_feed]:
                items.append({
                    "topic": topic,
                    "title": entry.get("title", "Untitled"),
                    "url": entry.get("link", ""),
                    "published": entry.get("published", ""),
                    "source": entry.get("source", {}).get("title", "Google News RSS"),
                })
        except Exception:
            continue
    # De-duplicate by headline and retain newest-looking feed order.
    seen, unique = set(), []
    for item in items:
        key = item["title"].strip().lower()
        if key and key not in seen:
            seen.add(key)
            unique.append(item)
    return unique
