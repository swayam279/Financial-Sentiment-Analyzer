from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage
from src.state import AgentState

def reporter_node(state: AgentState):
    """
    Node responsibility: Synthesis and reporting using Google Gemini.
    """
    print("\n--- [Node: Reporter] Writing Final Report (via Gemini) ---")
    
    # Initialize Google Gemini
    # 'gemini-1.5-flash' is the fastest/cheapest model, perfect for this.
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
    
    # Unpack State
    ticker = state["stock_ticker"]
    headlines = state.get("news_headlines", [])
    sentiment = state.get("sentiment_data", {})
    
    # Format the Prompt
    # Handle cases where headlines might be empty
    if not headlines:
        headline_str = "No recent news found."
    else:
        headline_str = "\n".join([f"- {h['headline']}" for h in headlines])
    
    prompt = f"""
    You are a Senior Financial Analyst. 
    
    Target Asset: {ticker}
    Technical Sentiment (FinBERT): {sentiment.get('label', 'Unknown')} (Confidence: {sentiment.get('score', 0.0):.2f})
    
    Recent News:
    {headline_str}
    
    Task:
    Write a concise executive summary (3-5 sentences). 
    1. Summarize the key news events.
    2. Explain how the sentiment model's score aligns (or conflicts) with the headlines.
    3. Provide a final 'Watch', 'Buy', or 'Sell' recommendation based on this short-term signal.
    """
    
    # Invoke LLM
    # Google models expect the API key in the environment variable 'GOOGLE_API_KEY',
    # which we set in the .env file.
    messages = [
        SystemMessage(content="You are a professional financial reporter."),
        HumanMessage(content=prompt)
    ]
    response = llm.invoke(messages)
    
    return {"final_report": response.content}