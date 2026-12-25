import json
from config import llm
from schemas import Review
from prompts import REVIEWER_PROMPT

review_llm  = llm.with_structured_output(Review)

def reviewer_node(state):

    print("\n[REVIEWER] Checking progress")

    response = review_llm.invoke([
        ("system", REVIEWER_PROMPT),
        (
            "human",
            json.dumps({
                "request": state["user_request"],
                "plan": state["plan"],
                "results": state["results"]
            })
        )
    ])

    return {
        "review_completed": response.completed,
        "review_reason": response.reason
    }

