from transformers import pipeline

# Load once (important for performance)
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")


def detect_fake_news(text: str):
    try:
        if not text or len(text.strip()) < 20:
            return {
                "label": "UNKNOWN",
                "confidence": 0.0,
                "message": "Text too short for analysis"
            }

        labels = ["REAL NEWS", "FAKE NEWS"]

        result = classifier(text, labels)

        top_label = result["labels"][0]
        confidence = float(result["scores"][0])

        # Normalize output
        if top_label == "REAL NEWS":
            label = "REAL"
        else:
            label = "FAKE"

        return {
            "label": label,
            "confidence": round(confidence, 3)
        }

    except Exception as e:
        return {
            "label": "ERROR",
            "confidence": 0.0,
            "message": str(e)
        }