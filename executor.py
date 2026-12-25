# Reads the current step.
# Looks up the tool.
# Executes the function.
# Stores the result.
# Advances to the next step.

from tools import TOOL_MAP

def executor_node(state):
    plan = state["plan"]
    index = state["current_step"]
    if index >= len(plan):
        return {}

    step = plan[index]
    tool_name = step["tool"]
    arguments = {
        key: value
        for key, value in step["arguments"].items()
        if value is not None
        }
    print(f"\n[EXECUTOR] Running {tool_name}")

    try:
        tool_function = TOOL_MAP[tool_name]
        output = tool_function(**arguments)

        result = {
            "step_id": step["step_id"],
            "status": "success",
            "output": str(output)
        }

    except Exception as error:
        result = {
            "step_id": step["step_id"],
            "status": "failed",
            "output": str(error)
        }  

    return {
        "results": state["results"] + [result],
        "current_step": index + 1
    }      