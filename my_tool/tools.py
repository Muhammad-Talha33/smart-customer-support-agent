from agents import function_tool, RunContextWrapper

# Fake orders database
ORDERS = {
    "1001": "Shipped – ETA 2 days",
    "1002": "Processing – expected ship in 3 days",
    "1003": "Delivered on 20 Aug",
    "1004": "Shipped – ETA 6 days",
    "1005": "Cancelled by user on 23 Aug",
    "1006": "Processing – expected ship in 4 days",
    "1007": "Delivered on 16 Aug",
}

FAQS = {
    "what is your return policy": "You can return any item within 14 days of delivery.",
    "do you ship internationally": "Yes, we ship to most countries worldwide.",
    "how long does shipping take": "Shipping usually takes 3-7 business days depending on your location.",
    "how can i track my order": "You can track your order by providing your order ID."
}


def is_order_tool_enabled(ctx: RunContextWrapper, agent) -> bool:
    # print("order_tool_enabled fire ---->")
    text = getattr(ctx.context, "last_user_message", "") or ""
    text = text.strip().lower()
    return (
        any(k in text for k in ["order", "status", "id"])
        or text.isdigit()
    )

def order_tool_error(ctx: RunContextWrapper, error: Exception) -> str:
    # Friendly error message
    return "Sorry, I couldn’t find that order ID. Please provide a valid one.(eg. 1001-1007)"

@function_tool(
    failure_error_function=order_tool_error
)
def get_order_status(order_id: str) -> str:
    """Return the status of the given order ID."""
    if order_id not in ORDERS:
        raise ValueError("Invalid order ID")
    return ORDERS[order_id]

@function_tool
def get_faq_answer(question: str) -> str:
    """Return answer for a basic FAQ question."""
    key = question.strip().lower()
    return FAQS.get(key, "Sorry, I don't have an answer for that question.")
