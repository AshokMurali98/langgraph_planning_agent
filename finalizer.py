import json

from config import llm
from prompts import FINAL_PROMPT


def finalizer_node(state):

    print("\n[FINALIZER] Generating answer")

    response = llm.invoke([
        ("system", FINAL_PROMPT),
        (
            "human",
            json.dumps({
                "request": state["user_request"],
                "results": state["results"],
                "review": state["review_reason"]
            })
        )
    ])

    return {
        "final_answer": response.content
    }