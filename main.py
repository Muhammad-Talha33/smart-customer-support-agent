import asyncio
from dataclasses import dataclass
from agents import Runner, InputGuardrailTripwireTriggered, set_tracing_disabled
from my_agent.customer_support_bot import BotAgent

set_tracing_disabled(True)

@dataclass
class MyContext:
    last_user_message: str = ""

async def main():
    context = MyContext()
    while True:
        msg = input("Enter you query: ")
        print("\n")
        if msg == "":
            break

        context.last_user_message = msg
        print("User:", msg, "\n")
        try:
         result = await Runner.run(BotAgent, msg, context=context)
         print("Bot:", result.final_output, "\n")
        except InputGuardrailTripwireTriggered as e:
            print("Warning: offensive input detected",e)

if __name__ == "__main__":
    asyncio.run(main())


