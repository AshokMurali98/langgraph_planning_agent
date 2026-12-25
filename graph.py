from langgraph.graph import (
    StateGraph,
    START,
    END
)

from langgraph.checkpoint.memory import InMemorySaver

from state import AgentState

from planner import planner_node
from executor import executor_node
from reviewer import reviewer_node
from replanner import replanner_node
from finalizer import finalizer_node

from config import MAX_REPLANS

def route_after_executor(state):

    if state["current_step"] < len(state["plan"]):
        return "executor"

    return "reviewer"

def route_after_review(state):

    if state["review_completed"]:
        return "finalizer"

    if state["replan_count"] >= MAX_REPLANS:
        return "finalizer"

    return "replanner"

builder = StateGraph(AgentState)

print("\n[GRAPH] Building state graph")

builder.add_node("planner", planner_node)
builder.add_node("executor", executor_node)
builder.add_node("reviewer", reviewer_node)
builder.add_node("replanner", replanner_node)
builder.add_node("finalizer", finalizer_node)

builder.add_edge(START, "planner")

builder.add_edge("planner", "executor")

builder.add_conditional_edges(
    "executor",
    route_after_executor
)

builder.add_conditional_edges(
    "reviewer",
    route_after_review
)

builder.add_edge("replanner", "executor")

builder.add_edge("finalizer", END)

checkpointer = InMemorySaver()

graph = builder.compile(
    checkpointer=checkpointer
)