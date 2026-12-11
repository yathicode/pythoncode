import asyncio
from agents import Agent, Runner


tutor = Agent(
    name="Python tutor",
    instructions=(
        "You are a patient Python tutor for beginners. "
        "Explain concepts in plain language, use short examples, "
        "and ask one guiding question when it would help the learner."
    ),
    model="gpt-6.2-astra",
)


async def main():
    result = await Runner.run(tutor, "What is a Python list?")
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())