import os
from dotenv import load_dotenv

# 1. LOAD ENV VARS FIRST (Before importing other src modules)
load_dotenv()

# 2. NOW import the graph (LangChain will see the keys now)
from src.graph import build_graph

def main():
    print("### Financial Sentiment Agent (LangGraph) ###")
    
    # Validation
    if not os.getenv("GOOGLE_API_KEY"):
        print("Error: GOOGLE_API_KEY is missing.")
        return
    if not os.getenv("LANGCHAIN_API_KEY"):
        print("Warning: LANGCHAIN_API_KEY is missing. Tracing will not work.")

    # User Input
    ticker = input("Enter a stock ticker (e.g., AAPL, NVDA, TSLA): ").strip().upper()
    if not ticker:
        print("Invalid ticker.")
        return

    # Initialize and Run
    print(f"\nInitializing agent for {ticker}...")
    app = build_graph()
    
    initial_state = {"stock_ticker": ticker}
    result = app.invoke(initial_state)

    print("\n" + "="*50)
    print(f"FINAL REPORT FOR {ticker}")
    print("="*50)
    print(result.get("final_report", "No report generated."))
    print("="*50)

if __name__ == "__main__":
    main()