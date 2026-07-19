from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from app.services.news_fetcher import fetch_news

model = SentenceTransformer("all-MiniLM-L6-v2")


def recommend_articles(user_text):
    try:
        if not user_text or not user_text.strip():
            return {"error": "Empty user input"}

        articles = fetch_news()
        print("NEWS API RAW RESPONSE:", articles)

        print("ARTICLES:", articles)

        if not articles:
            return {"message": "No news found from API"}

        news_texts = [a["content"] for a in articles]

        news_embeddings = model.encode(news_texts, normalize_embeddings=True)
        user_embedding = model.encode([user_text], normalize_embeddings=True)[0]

        scores = cosine_similarity([user_embedding], news_embeddings)[0]

        results = []
        for i, article in enumerate(articles):
            results.append({
                "title": article["title"],
                "content": article["content"],
                "score": float(scores[i])
            })

        results.sort(key=lambda x: x["score"], reverse=True)

        return {
            "query": user_text,
            "recommendations": results[:5]
        }

    except Exception as e:
        return {"error": str(e)}