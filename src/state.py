import operator
from typing import Annotated, TypedDict, List, Dict

class AgentState(TypedDict):
    """
    The dictionary that holds the context of the workflow.
    """
    stock_ticker: str              # Input: The stock we are analyzing
    news_headlines: List[Dict]     # Data: Fetched from NewsAPI
    sentiment_data: Dict           # Analysis: Output from FinBERT
    final_report: str              # Output: The final LLM summary
    loop_step: int                # Control: Tracks how many times we've looped