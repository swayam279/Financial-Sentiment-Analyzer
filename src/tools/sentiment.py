from typing import List, Dict
from transformers import BertTokenizer, BertForSequenceClassification, pipeline

# Load FinBERT model and tokenizer
print("   [System] Loading FinBERT model... (This usually takes a while)")
try:
    _tokenizer = BertTokenizer.from_pretrained('yiyanghkust/finbert-tone')
    _model = BertForSequenceClassification.from_pretrained('yiyanghkust/finbert-tone')
    _nlp_pipeline = pipeline("sentiment-analysis", model=_model, tokenizer=_tokenizer)
    print("   [System] FinBERT loaded successfully.")
except Exception as e:
    print(f"   [System Error] Failed to load FinBERT: {e}")
    _nlp_pipeline = None

def analyze_sentiment(headlines: List[str]) -> Dict[str, any]:
    """
    Analyzes a list of headlines using FinBERT and returns the aggregated sentiment.
    """
    if not _nlp_pipeline or not headlines:
        return {"label": "Neutral", "score": 0.0, "details": []}

    # Run inference on the list of texts
    results = _nlp_pipeline(headlines)
    
    # Aggregation Logic
    # We sum the confidence scores for each category
    scores = {"Positive": 0.0, "Negative": 0.0, "Neutral": 0.0}
    
    for res in results:
        label = res['label']
        score = res['score']
        scores[label] += score

    # Normalize (average)
    count = len(headlines)
    avg_scores = {k: v / count for k, v in scores.items()}
    
    # Find the dominant sentiment
    dominant_label = max(avg_scores, key=avg_scores.get)
    confidence = avg_scores[dominant_label]

    return {
        "label": dominant_label,
        "score": confidence,
        "details": results # Returning raw details can be useful for debugging
    }

# Test block
if __name__ == "__main__":
    dummy_news = [
        "Stocks rally as inflation data shows improvement.",
        "Company misses earnings expectations by wide margin."
    ]
    print(analyze_sentiment(dummy_news))