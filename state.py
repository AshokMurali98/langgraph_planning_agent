# State is the shared data passed between LangGraph nodes.

from typing import TypedDict

class AgentState(TypedDict):
    user_request: str
    plan: list[dict]
    current_step: int
    results: list[dict]
    review_Completed: bool
    review_reason: str
    replan_count: int
    final_answer: str
