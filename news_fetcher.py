import requests
import os
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
print("🔥 API KEY =", NEWS_API_KEY)


def fetch_news():
    url = "https://newsapi.org/v2/top-headlines"

    params = {
        "country": "us",   # 🔥 change from "in" to "us" for testing
        "apiKey": NEWS_API_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    print("🔥 NEWS API RESPONSE:", data)

    if data.get("status") != "ok":
        raise Exception(data.get("message"))

    articles = []

    for item in data.get("articles", []):
        title = item.get("title")

        # 🔥 DO NOT REQUIRE description (this is your bug)
        content = item.get("description") or item.get("content") or ""

        if title:
            articles.append({
                "title": title,
                "content": content
            })

    return articles