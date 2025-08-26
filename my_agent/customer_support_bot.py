from agents import Agent, handoff, ModelSettings
from guardrail_functions.check_input import check_input
from my_confg.gemini_confg import MODEL
from my_tool.tools import get_order_status, is_order_tool_enabled, get_faq_answer

# Human agent for escalation
HumanAgent = Agent(
    name="HumanAgent",
    instructions="You are a human support agent. Assist politely when the bot hands off.", 
    model= MODEL
)

# Bot agent setup
BotAgent = Agent(
    name="BotAgent",
    instructions=(
        "You are a smart customer support bot. "
        "Use get_order_status tool when users ask about order status. "
        "Use get_faq_answer tool for common product FAQs. "
        "Otherwise, respond with a helpful message or hand off to human if needed."
    ),
    tools=[get_order_status, get_faq_answer],
    handoffs=[handoff(agent=HumanAgent, tool_name_override="escalate", tool_description_override="Escalate to human support", is_enabled=is_order_tool_enabled)],
    model_settings=ModelSettings(tool_choice="auto"),
    model=MODEL,
    input_guardrails=[check_input]
)