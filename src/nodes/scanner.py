from src.state import AgentState
from src.tools.search import fetch_news_articles

def market_scanner_node(state: AgentState):
    ticker = state["stock_ticker"]
    loop_step = state.get("loop_step", 0)  # Default to 0 if not set

    query = ticker
    
    # If this is a retry (loop > 0), make the search more specific
    if loop_step > 0:
        query = f"{ticker} financial analysis market outlook"
        print(f"\n--- [Node: Market Scanner] Re-trying with deeper search: '{query}' ---")
    else:
        print(f"\n--- [Node: Market Scanner] Gathering info for {ticker} ---")
    
    headlines = fetch_news_articles(query)
    
    return {"news_headlines": headlines, "loop_step": loop_step + 1}