
# Tokens and cost.
import csv
import os
from datetime import datetime

PRICES = {
    "gemini-3.5-flash": {"input": 1.50, "output": 9.00},
    "gemini-3.5-flash-lite": {"input": 0.30, "output": 2.50},
}


LOG_FILE = "token_log.csv"


def message_cost(model, input_tokens, output_tokens, thinking_tokens):
    """Return what one message would cost in dollars on the paid tier."""
    price = PRICES.get(model)
    if price is None:
        return 0.0  
    input_cost = input_tokens / 1_000_000 * price["input"]
    output_cost = (output_tokens + thinking_tokens) / 1_000_000 * price["output"]
    return input_cost + output_cost


def format_cost(dollars):
    """Show small amounts clearly, e.g. $0.00042 instead of $0.00."""
    if dollars < 0.01:
        return f"${dollars:.5f}"
    return f"${dollars:.2f}"


def log_message(mode, model, input_tokens, output_tokens, thinking_tokens, cost):
    """Add one row to token_log.csv (creates the file the first time)."""
    is_new_file = not os.path.exists(LOG_FILE)
    with open(LOG_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        if is_new_file:
            writer.writerow(["time", "mode", "model", "input_tokens",
                             "output_tokens", "thinking_tokens", "cost_usd"])
        writer.writerow([datetime.now().isoformat(timespec="seconds"), mode,
                         model, input_tokens, output_tokens, thinking_tokens,
                         f"{cost:.6f}"])


def token_stats(text, token_count):
    """
    Numbers for the "How text becomes tokens" demo.
    token_count comes from Gemini (llm.count_tokens), so it's exact.
    """
    characters = len(text)
    words = len(text.split())
    return {
        "Characters": characters,
        "Words": words,
        "Tokens": token_count,
        "Characters per token": round(characters / token_count, 2) if token_count else 0,
        "Cost as input (3.5 Flash)": format_cost(
            message_cost("gemini-3.5-flash", token_count, 0, 0)),
    }
