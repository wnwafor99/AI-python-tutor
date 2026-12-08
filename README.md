# AI Python Tutor

A chat app that helps beginners learn Python. Built with **Streamlit** (the web page) and **Google Gemini** (the free Flash model). Final project for an AI course.

## Tutor scope

- **Audience:** complete beginners with little or no programming experience.
- **Topics:** variables, data types, input/output, conditionals, loops (`for`, `while`), lists, dictionaries, strings, and functions.
- **Types of help:**
  - Explain concepts
  - Show example code
  - Debug code
  - Create practice exercises
  - Give feedback on answers

## Progress

- [x] **Step 1:** Working chat (the page, the Gemini connection and the basic tutor prompt)
- [x] **Step 2:** Five tutoring modules, auto mode router, token/cost counter
- [ ] **Step 3:** Test and evaluate each module
- [ ] **Step 4:** Report and video demo

## Files

| File | What it does |
|------|--------------|
| `app.py` | The Streamlit chat page. Sidebar has the mode picker and the token/cost counter. Keeps the conversation history. |
| `llm.py` | The only file that calls Gemini. Streams the reply and returns the token counts. |
| `prompts.py` | One shared tutor prompt plus one prompt per mode, each with a fixed answer format. |
| `router.py` | Auto mode: keyword rules that pick the mode for each message. |
| `tokens.py` | Works out what each message would cost on Gemini's paid tier, logs it to `token_log.csv`, and powers the "How text becomes tokens" demo. |
| `evaluate.py` | Tests the router and all five modules, saves the answers and a score sheet in `evaluation/`. |
| `requirements.txt` | The Python packages the project needs. |
| `.streamlit/secrets.toml.example` | Template for your API key file. |

## Tutor modes

Pick a mode in the sidebar, or leave it on **Auto**.

| Mode | Answer format |
|------|---------------|
| Explain | Concept Explanation / Code Example / Practice Exercise |
| Example | Example / Output / Line by Line / Try Changing This |
| Debug | What's wrong / Why it happens / Fixed code / Tip |
| Exercise | Exercise / Example Input/Output / Hint |
| Feedback | Result / What You Did Well / What to Improve / Next Step |

**Auto mode rules** (checked in order, the first match wins):
1. Code plus a word like "error", "why" or "fix", or a Python error name like `NameError` → **Debug**
2. "exercise", "practice", "quiz", "challenge" → **Exercise**
3. "example", "show me", "demo" → **Example**
4. A reply right after an exercise (or code sent after an Explain practice task) → **Feedback**
5. Anything else → **Explain**

## How to run it

1. **Get a free Gemini API key** at <https://aistudio.google.com/apikey>.

2. **Create a virtual environment and install the packages:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
   Keep the project out of iCloud-synced folders (like Documents or Desktop with
   iCloud Drive on). iCloud can move the library files in `.venv` to the cloud,
   and then the app freezes on startup.

3. **Add your API key:** copy the example file and paste your key into the copy:
   ```bash
   cp .streamlit/secrets.toml.example .streamlit/secrets.toml
   ```
   `secrets.toml` is in `.gitignore`, so your key is never uploaded to GitHub.

4. **Start the app** (run the `source` line from step 2 first in every new terminal):
   ```bash
   source .venv/bin/activate
   streamlit run app.py
   ```
   Your browser opens at <http://localhost:8501>.

## Evaluation

```bash
python evaluate.py           # run the tests (about 2 minutes, free tier)
python evaluate.py summary   # average the scores you filled in
```

1. **Router test** (no API calls): 18 sample messages, checks that Auto mode picks the right module.
2. **Module test:** 3 fixed questions per module (15 in total), including the handout's example questions. Each answer is checked automatically for:
   - **Format:** are all the module's headings there, in order?
   - **Code:** do all the `python` code blocks have valid syntax? (checked with `ast.parse`, without running the code)
   - **Speed, tokens and cost**
3. Each run is saved in its own folder, `evaluation/run_<date>_<time>/`:
   - `answers.md`: every question, what a good answer needs, and the tutor's answer
   - `scores.csv`: score each answer from 1 to 5 for **correctness**, **clarity** and **usefulness**

## Example questions to try

- "What is a variable?"
- "Show me an example of a for loop."
- "Why doesn't this work? `print("hi"`"
- "Give me a practice problem about while loops."
