from langgraph.graph import StateGraph, END
from src.state import AgentState
from src.nodes.scanner import market_scanner_node
from src.nodes.analyst import sentiment_analyst_node
from src.nodes.reporter import reporter_node

# 1. Define the Decision Logic
def should_continue(state: AgentState):
    """
    Decides if we should loop back or finish.
    """
    sentiment = state.get("sentiment_data", {})
    loop_step = state.get("loop_step", 0)
    
    # Logic: If sentiment is Neutral AND we haven't retried yet...
    if sentiment.get("label") == "Neutral" and loop_step <= 1:
        print("   [Decision] Sentiment is ambiguous. Looping back for better data.")
        return "retry"
    
    # Otherwise, go to reporter
    print("   [Decision] Sufficient signal found. Proceeding to report.")
    return "continue"

def build_graph():
    workflow = StateGraph(AgentState)

    # Add Nodes
    workflow.add_node("market_scanner", market_scanner_node)
    workflow.add_node("sentiment_analyst", sentiment_analyst_node)
    workflow.add_node("reporter", reporter_node)

    # Set Entry Point
    workflow.set_entry_point("market_scanner")

    # Standard Edge: Scanner -> Analyst
    workflow.add_edge("market_scanner", "sentiment_analyst")

    # CONDITIONAL EDGE: Analyst -> (Decision) -> Scanner OR Reporter
    workflow.add_conditional_edges(
        "sentiment_analyst",       # Where the edge starts
        should_continue,           # The function that decides
        {                          # The map of outputs
            "retry": "market_scanner",
            "continue": "reporter"
        }
    )

    # Standard Edge: Reporter -> End
    workflow.add_edge("reporter", END)

    return workflow.compile()