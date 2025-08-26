# Smart Customer Support Bot

## Objective
Create a customer support bot using OpenAI's Agent SDK that can handle basic FAQs, fetch order statuses, and escalate to a human agent when necessary. The bot should also implement guardrails to ensure positive interactions and showcase advanced features of the SDK.

---

## Features
- Answer basic product FAQs using `get_faq_answer` tool
- Fetch order status using `get_order_status` tool
- Escalate to a human agent for complex queries or negative sentiment
- Enforce guardrails to block or warn against negative/offensive input
- Show usage of `model_settings`
- Logs all tool invocations and handoffs for traceability

---

## Agents
1. **BotAgent**: Handles FAQs, order lookup, and general assistance  
2. **HumanAgent**: Handles escalated queries from BotAgent

---

## Tools
- `get_order_status(order_id)` → fetches order status  
- `get_faq_answer(question)` → returns answer for common FAQs

---

## Guardrails
- `check_input` → detects offensive/negative user input and triggers warning

---

## Logs / Demonstration

### Figure 1: Order Status Query (Valid ID)
![Alt text](Logs/Log1.PNG)

> **Description:** Shows BotAgent correctly fetching order status using get_order_status tool`.

### Figure 2: Order Status Query (Invalid ID)
![Alt text](Logs/Log2.PNG)

> **Description:** Demonstrates friendly error handling from failure_error_function`.

### Figure 3: FAQ Query (Known Question)
![Alt text](Logs/Log3.PNG)

> **Description:** Bot uses get_faq_answer tool to respond to a common FAQ`.

### Figure 4: FAQ Query (Unknown Question)
![Alt text](Logs/Log4.PNG)

> **Description:** Bot handles unknown FAQs politely or escalates as needed`.

### Figure 5: Guardrail Trigger (Negative Input)
![Alt text](Logs/Log5.PNG)

> **Description:** Demonstrates input guardrail detecting offensive/negative language and triggering a warning using check_input`.

### Figure 6: Agent Handoff to Human
![Alt text](Logs/Log6.PNG)

> **Description:** Shows BotAgent triggering handoff to HumanAgent for complex or sensitive queries`.

--

## Notes
- Tools used: `get_order_status` (order queries), `get_faq_answer` (FAQs)  
- Guardrail: `check_input` detects negative/offensive user input  
- `tool_choice="auto"` ensures bot auto-selects correct tool  
- Logs demonstrate all assignment features: FAQs, order tracking, guardrails, handoff, and error handling
