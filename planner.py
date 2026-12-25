from config import llm
from schemas import Plan
from prompts import PLANNER_PROMPT

planner_llm  = llm.with_structured_output(Plan)

def planner_node(state):
    print("\n[PLANNER] Creating plan")

    response = planner_llm.invoke([
        ("system", PLANNER_PROMPT),
        ("human", state["user_request"])
    ])

    return {
        "plan":[
            step.model_dump()
            for step in response.steps
        ],
        "current_step": 0
    }



