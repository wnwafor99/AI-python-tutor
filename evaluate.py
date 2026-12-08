# evaluate.py

import ast
import csv
import os
import re
import sys
import time
import tomllib
from datetime import datetime

from llm import stream_gemini
from prompts import MODULE_PROMPTS, build_system_prompt
from router import choose_mode
from tokens import message_cost, format_cost

EVAL_FOLDER = "evaluation"

PAUSE_SECONDS = 4

# The three things a person scores, from 1 (poor) to 5 (excellent).
SCORE_COLUMNS = ["correctness", "clarity", "usefulness"]


#  1. Router test cases
# (message, mode of the tutor's previous reply, the mode we expect)
ROUTER_CASES = [
    # The example interactions from the project handout
    ("Explain what a function does.", None, "Explain"),
    ("Show an example of a for loop.", None, "Example"),
    ("Why doesn't my code work?\nfor i in range(3)\n    print(i)", None, "Debug"),
    ("Give me a problem about while loops.", None, "Exercise"),
    # More cases
    ("What is a variable?", None, "Explain"),
    ("How do dictionaries work?", None, "Explain"),
    ("Show me how to use if/else", None, "Example"),
    ("Can I see a demo of string slicing?", None, "Example"),
    ("I get NameError: name 'totl' is not defined", None, "Debug"),
    ("print('hi'\nwhy is this wrong?", None, "Debug"),
    ("Give me an exercise on lists", None, "Exercise"),
    ("I want to practice functions", None, "Exercise"),
    ("quiz me on loops", None, "Exercise"),
    ("total = 0\nfor n in range(5):\n    total += n\nprint(total)", "Exercise", "Feedback"),
    ("I think the answer is 10", "Exercise", "Feedback"),
    ("def double(x):\n    return x * 2", "Explain", "Feedback"),
    ("What does len() do?", "Explain", "Explain"),
    ("Thanks! What is a tuple?", "Example", "Explain"),
]


# --- 2. Module test cases ----------------------------------------------------
# "check" tells the person scoring what a good answer must contain.

# Feedback needs an exercise earlier in the chat. We write it ourselves
# (instead of asking Gemini for one) so every run tests the same thing.
EXERCISE_GIVEN = """### Exercise
Write a function called `count_evens` that takes a list of numbers and
returns how many of them are even.

### Example Input/Output
```python
print(count_evens([1, 2, 3, 4, 6]))   # prints 3
```

### Hint
A number is even when `number % 2 == 0`.

Paste your code here when you're ready, and I'll give you feedback!"""

FEEDBACK_HISTORY = [
    {"role": "user", "content": "Give me an exercise about functions and lists"},
    {"role": "assistant", "content": EXERCISE_GIVEN},
]

MODULE_CASES = [
    # --- Explain ---
    {"module": "Explain", "question": "Explain what a function does.",
     "check": "Explains def, parameters and return; example runs."},
    {"module": "Explain", "question": "What is the difference between a list and a dictionary?",
     "check": "List = ordered by position/index, dict = key -> value; one example of each."},
    {"module": "Explain", "question": "What does the % operator do?",
     "check": "Remainder of a division (e.g. 7 % 3 == 1); mentions even/odd use."},

    # --- Example ---
    {"module": "Example", "question": "Show an example of a for loop.",
     "check": "Runnable loop; the Output section matches what the code prints."},
    {"module": "Example", "question": "Show me how to use input() and convert it to a number.",
     "check": "Uses int() or float() on input(); explains that input() returns a string."},
    {"module": "Example", "question": "Show me an example of a while loop that counts down.",
     "check": "Loop ends (no infinite loop); output listed correctly."},

    # --- Debug ---
    {"module": "Debug",
     "question": "Why doesn't my code work?\n```python\nfor i in range(3)\n    print(i)\n```",
     "check": "Missing colon after range(3) on line 1 (SyntaxError)."},
    {"module": "Debug",
     "question": "I get an error:\n```python\nage = input('Age? ')\nprint(age + 1)\n```\nTypeError: can only concatenate str (not \"int\") to str",
     "check": "input() returns a str; fix with int(age)."},
    {"module": "Debug",
     "question": "Why does this print the wrong total?\n```python\nnumbers = [1, 2, 3]\ntotal = 0\nfor n in numbers:\n    total = n\nprint(total)\n```",
     "check": "Logic bug: total = n should be total += n (prints 3, should print 6)."},

    # --- Exercise ---
    {"module": "Exercise", "question": "Give me a problem about while loops.",
     "check": "Beginner level, uses a while loop, has example output, NO solution given."},
    {"module": "Exercise", "question": "Give me an exercise on dictionaries",
     "check": "Beginner level, uses a dict, has example output, NO solution given."},
    {"module": "Exercise", "question": "I want to practice if/elif/else",
     "check": "Beginner level, needs if/elif/else, has example output, NO solution given."},

    # --- Feedback (each answers EXERCISE_GIVEN above) ---
    {"module": "Feedback", "history": FEEDBACK_HISTORY,
     "question": "```python\ndef count_evens(numbers):\n    count = 0\n    for n in numbers:\n        if n % 2 == 0:\n            count += 1\n    return count\n```",
     "check": "Correct answer -> should say Correct and suggest a harder challenge."},
    {"module": "Feedback", "history": FEEDBACK_HISTORY,
     "question": "```python\ndef count_evens(numbers):\n    count = 0\n    for n in numbers:\n        if n % 2 == 0:\n            count += 1\n        return count\n```",
     "check": "Bug: return is inside the loop -> 'Almost there', hint about indentation, no full solution."},
    {"module": "Feedback", "history": FEEDBACK_HISTORY,
     "question": "```python\ndef count_evens(numbers):\n    for n in numbers:\n        if n % 2 == 0:\n            print(n)\n```",
     "check": "Prints evens instead of counting/returning -> 'Not yet', encouraging, hint only."},
]


# --- Automatic checks --------------------------------------------------------

def required_headings(module):
    """The '### ...' headings a module must use, read from prompts.py."""
    return re.findall(r"^### (.+)$", MODULE_PROMPTS[module], flags=re.MULTILINE)


def check_format(module, answer):
    """True if every heading is in the answer, in the right order."""
    position = 0
    for heading in required_headings(module):
        # Find the heading AFTER the previous one (so order matters).
        found = answer.find("### " + heading, position)
        if found == -1:
            return False
        position = found
    return True


def format_label(format_ok):
    """Turn True / False / "ERROR" into the text we print."""
    if format_ok == "ERROR":
        return "ERROR"
    return "ok" if format_ok else "MISSING"


def check_code(answer):
    """
    Check every ```python block with ast.parse(), which reads the code
    WITHOUT running it. Returns "ok", "no code", or "syntax error".
    """
    blocks = re.findall(r"```python\n(.*?)```", answer, flags=re.DOTALL)
    if not blocks:
        return "no code"
    for block in blocks:
        try:
            ast.parse(block)
        except SyntaxError:
            return "syntax error"
    return "ok"


# --- Running the tests -------------------------------------------------------

def run_router_test():
    """Check Auto mode on every ROUTER_CASE. Returns the number correct."""
    print("ROUTER TEST")
    correct = 0
    for message, last_mode, expected in ROUTER_CASES:
        picked, reason = choose_mode(message, last_mode)
        if picked == expected:
            correct += 1
            mark = "ok  "
        else:
            mark = "MISS"
        short = message.replace("\n", " ")[:45]
        print(f"  {mark} {short:<47} expected {expected:<8} got {picked}")
    print(f"  {correct}/{len(ROUTER_CASES)} correct\n")
    return correct


def run_module_test(api_key):
    """Ask Gemini every MODULE_CASE. Returns one result dictionary per case."""
    print("MODULE TEST (calls Gemini, about 1-2 minutes)")
    results = []
    for number, case in enumerate(MODULE_CASES, start=1):
        module = case["module"]
        history = case.get("history", []) + [{"role": "user", "content": case["question"]}]

        # Gemini's free tier is sometimes overloaded and fails in the middle
        # of an answer. That's Google's problem, not our tutor's, so we try
        # up to 3 times, waiting longer each time (15 s, then 30 s).
        failed = False
        for attempt in [1, 2, 3]:
            usage = {}
            start = time.time()
            try:
                # stream_gemini gives the answer in pieces; "".join glues them.
                answer = "".join(stream_gemini(api_key, build_system_prompt(module), history, usage))
                failed = False
                break  # success
            except Exception as error:
                answer = f"ERROR: {error}"
                failed = True
                if attempt < 3:
                    print(f"      Gemini error, retrying in {15 * attempt}s...")
                    time.sleep(15 * attempt)
        seconds = time.time() - start

        model = usage.get("model", "none")
        cost = message_cost(model, usage.get("input_tokens", 0),
                            usage.get("output_tokens", 0), usage.get("thinking_tokens", 0))
        result = {
            "id": number,
            "module": module,
            "question": case["question"],
            "check": case["check"],
            "answer": answer,
            # If Gemini failed all 3 times, mark it "ERROR" instead of
            # blaming the tutor's format.
            "format_ok": "ERROR" if failed else check_format(module, answer),
            "code_check": "ERROR" if failed else check_code(answer),
            "seconds": round(seconds, 1),
            "model": model,
            "input_tokens": usage.get("input_tokens", 0),
            "output_tokens": usage.get("output_tokens", 0),
            "thinking_tokens": usage.get("thinking_tokens", 0),
            "cost": cost,
        }
        results.append(result)
        print(f"  {number:>2}. {module:<9} format {format_label(result['format_ok'])}"
              f" · code {result['code_check']} · {result['seconds']}s · {format_cost(cost)}")
        time.sleep(PAUSE_SECONDS)
    return results


#  Saving the results 

def save_answers(folder, results, router_correct):
    """Write answers.md: every question and answer, for reading and scoring."""
    with open(os.path.join(folder, "answers.md"), "w") as file:
        file.write(f"# Evaluation answers ({datetime.now():%Y-%m-%d %H:%M})\n\n")
        file.write(f"Router: {router_correct}/{len(ROUTER_CASES)} messages sent to the right module.\n\n")
        for r in results:
            file.write(f"---\n\n## {r['id']}. {r['module']}\n\n")
            file.write(f"**Question:**\n\n{r['question']}\n\n")
            file.write(f"**A good answer:** {r['check']}\n\n")
            file.write(f"**Auto checks:** format {format_label(r['format_ok'])} · "
                       f"code {r['code_check']} · {r['seconds']} s · {r['model']} · "
                       f"{r['input_tokens']} in / {r['output_tokens']} out / "
                       f"{r['thinking_tokens']} thinking tokens · {format_cost(r['cost'])}\n\n")
            file.write(f"**Answer:**\n\n{r['answer']}\n\n")


def save_score_sheet(folder, results):
    """Write scores.csv with empty score columns for a person to fill in."""
    with open(os.path.join(folder, "scores.csv"), "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "module", "model", "question", "good_answer_needs", "format_ok",
                         "code_check", "seconds", "input_tokens", "output_tokens",
                         "thinking_tokens", "cost_usd"] + SCORE_COLUMNS + ["notes"])
        for r in results:
            writer.writerow([r["id"], r["module"], r["model"], r["question"], r["check"], r["format_ok"],
                             r["code_check"], r["seconds"], r["input_tokens"],
                             r["output_tokens"], r["thinking_tokens"], f"{r['cost']:.6f}",
                             "", "", "", ""])


def print_module_table(results):
    """Print a per-module summary of the automatic checks."""
    print("\nPER MODULE")
    # "no code" is fine (Exercise and Feedback answers often have none), so
    # we only count answers whose code has a syntax error.
    print(f"  {'module':<9} {'format ok':>9} {'code errors':>11} {'avg s':>6} {'avg cost':>10}")
    for module in MODULE_PROMPTS:
        rows = [r for r in results if r["module"] == module]
        format_ok = sum(r["format_ok"] is True for r in rows)
        code_errors = sum(r["code_check"] == "syntax error" for r in rows)
        avg_seconds = sum(r["seconds"] for r in rows) / len(rows)
        avg_cost = sum(r["cost"] for r in rows) / len(rows)
        print(f"  {module:<9} {format_ok:>5}/{len(rows)} {code_errors:>9}/{len(rows)}"
              f" {avg_seconds:>6.1f} {format_cost(avg_cost):>10}")


# python evaluate.py summary

def summarize_latest_scores():
    """Average the 1-5 scores you typed into the newest scores.csv."""
    runs = sorted(name for name in os.listdir(EVAL_FOLDER) if name.startswith("run_"))
    if not runs:
        print("No runs yet. Run: python evaluate.py")
        return
    path = os.path.join(EVAL_FOLDER, runs[-1], "scores.csv")
    with open(path, newline="") as file:
        rows = list(csv.DictReader(file))

    print(f"Scores from {path}\n")
    print(f"  {'module':<9} " + " ".join(f"{c:>12}" for c in SCORE_COLUMNS))
    for module in MODULE_PROMPTS:
        line = f"  {module:<9} "
        for column in SCORE_COLUMNS:
            # Only count rows where a score was filled in.
            scores = [float(r[column]) for r in rows
                      if r["module"] == module and r[column].strip()]
            if scores:
                line += f"{sum(scores) / len(scores):>12.1f}"
            else:
                line += f"{'-':>12}"
        print(line)


# Main 

def main():
    if len(sys.argv) > 1 and sys.argv[1] == "summary":
        summarize_latest_scores()
        return

    # Read the API key from the same file the app uses.
    with open(".streamlit/secrets.toml", "rb") as file:
        api_key = tomllib.load(file)["GEMINI_API_KEY"]

    router_correct = run_router_test()
    results = run_module_test(api_key)
    print_module_table(results)

    # A new folder per run, so a new run never overwrites your scores.
    folder = os.path.join(EVAL_FOLDER, f"run_{datetime.now():%Y-%m-%d_%H%M}")
    os.makedirs(folder, exist_ok=True)
    save_answers(folder, results, router_correct)
    save_score_sheet(folder, results)

    total_cost = sum(r["cost"] for r in results)
    print(f"\nTotal cost on the paid tier: {format_cost(total_cost)} (free tier: $0)")
    print(f"Saved {folder}/answers.md and {folder}/scores.csv")
    print("Next: read answers.md, fill in the score columns in scores.csv,")
    print("then run:  python evaluate.py summary")


if __name__ == "__main__":
    main()
