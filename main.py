import asyncio
from agents import InputGuardrailTripwireTriggered, OutputGuardrailTripwireTriggered, Runner
from my_agent.guardrail_agents import general_agent


async def main():
    try:
        msg = input("Enter your question: ")
        result = await Runner.run(general_agent, msg)
        print(f"\nFinal Output: {result.final_output}")

    except InputGuardrailTripwireTriggered:
        print("Error: Invalid prompt (not math related).")
    except OutputGuardrailTripwireTriggered:
        print("Error: Output contained political content.")

if __name__ == "__main__":
    asyncio.run(main())