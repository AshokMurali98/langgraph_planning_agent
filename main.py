import uuid

from graph import graph


def main():

    print("\nLangGraph Planning Agent Started")

    while True:

        user_input = input("\nYou: ").strip()

        if user_input.lower() == "exit":
            break

        if not user_input:
            continue

        initial_state = {
            "user_request": user_input,
            "plan": [],
            "current_step": 0,
            "results": [],
            "review_completed": False,
            "review_reason": "",
            "replan_count": 0,
            "final_answer": ""
        }

        config = {
            "configurable": {
                "thread_id": str(uuid.uuid4())
            }
        }

        try:

            result = graph.invoke(
                initial_state,
                config={
        "configurable": {
            "thread_id": str(uuid.uuid4())
        },
        "recursion_limit": 50
    }
            )

            print(
                "\nAgent:",
                result["final_answer"]
            )

        except Exception as error:

            print(
                f"\nError: {error}"
            )


if __name__ == "__main__":
    main()