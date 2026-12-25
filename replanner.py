import json

from config import llm
from schemas import Plan
from prompts import REPLANNER_PROMPT


replanner_llm = llm.with_structured_output(Plan)


def replanner_node(state):

    print("\n[REPLANNER] Revising plan")

    context = {
        "request": state["user_request"],
        "previous_plan": state["plan"],
        "results": state["results"],
        "review_reason": state["review_reason"]
    }

    response = replanner_llm.invoke([
        ("system", REPLANNER_PROMPT),
        ("human", json.dumps(context))
    ])

    return {
        "plan": [
            step.model_dump()
            for step in response.steps
        ],
        "current_step": 0,
        "replan_count": state["replan_count"] + 1
    }