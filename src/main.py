import asyncio

from langchain.messages import HumanMessage

from .agents.main_agent import initialize_main_agent


async def main():
    wedding_agent = await initialize_main_agent()

    print("Wedding Planner Assistant is ready!")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        response = await wedding_agent.ainvoke(
            {
                "messages": [
                    HumanMessage(content=user_input)
                ]
            },
            config={
                "configurable": {
                    "thread_id": "wedding-planner-1"
                }
            }
        )

        print("\nAssistant:", response["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
