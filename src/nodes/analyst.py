from src.state import AgentState
from src.tools.sentiment import analyze_sentiment

def sentiment_analyst_node(state: AgentState):
    """
    Node responsibility: specific data analysis.
    """
    headlines = state.get("news_headlines", [])
    
    # Extract just the text for FinBERT (ignoring links for now)
    headline_texts = [h["headline"] for h in headlines]
    
    print(f"\n--- [Node: Sentiment Analyst] Analyzing {len(headline_texts)} headlines ---")
    
    # Use the Tool
    sentiment_result = analyze_sentiment(headline_texts)
    
    print(f"   Analysis Result: {sentiment_result['label']} ({sentiment_result['score']:.2f})")
    
    return {"sentiment_data": sentiment_result}