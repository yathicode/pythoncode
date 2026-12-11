import feedparser

feed = feedparser.parse("https://feeds.bbci.co.uk/news/rss.xml")

for entry in feed.entries:
    print(entry.title)
