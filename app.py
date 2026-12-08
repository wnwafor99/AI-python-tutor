
# The web page for  AI Python Tutor, built with Streamlit.


import streamlit as st

from llm import stream_gemini, friendly_error   
from prompts import build_system_prompt                       
from router import choose_mode                                
from tokens import message_cost, format_cost, log_message

# The modes shown in the sidebar. "Auto" lets router.py decide.
MODES = ["Auto", "Explain", "Example", "Debug", "Exercise", "Feedback"]

MODE_DESCRIPTIONS = {
    "Auto": "  the best mode for each message is picked automatically.",
    "Explain": "Explains a Python concept simply.",
    "Example": "Shows example code, explained line by line.",
    "Debug": "Finds and explains errors in your code.",
    "Exercise": "Gives you a short practice problem.",
    "Feedback": "Checks your answer to an exercise.",
}

MODE_STYLES = {
    "Explain": {"color": "blue", "icon": ":material/lightbulb:"},
    "Example": {"color": "green", "icon": ":material/code:"},
    "Debug": {"color": "red", "icon": ":material/bug_report:"},
    "Exercise": {"color": "orange", "icon": ":material/fitness_center:"},
    "Feedback": {"color": "violet", "icon": ":material/fact_check:"},
}


AVATARS = {"user": ":material/person:", "assistant": ":material/school:"}


STARTER_QUESTIONS = [
    "What is a variable?",
    "Show me an example of a for loop",
    "Give me a practice problem about lists",
    "Why do I get IndentationError?",
]

# Page setup 
st.set_page_config(page_title="AI Python Tutor", page_icon=":material/school:")
st.title("AI Python Tutor")
st.caption("Learn Python step by step: concepts, examples, debugging and practice.")

#Load the API key 
try:
    has_key = "GEMINI_API_KEY" in st.secrets
except Exception:
    has_key = False

if not has_key:
    st.error(
        "No API key found. Create the file .streamlit/secrets.toml with this line:\n\n"
        'GEMINI_API_KEY = "your-key-here"'
    )
    st.stop()  # stop running the rest of the page

api_key = st.secrets["GEMINI_API_KEY"]

#  Remember the conversation 
if "messages" not in st.session_state:
    st.session_state.messages = []


def usage_caption(message):
    """The small grey line under each tutor reply."""
    return (
        f"{message['mode']} mode · {message['model']} · "
        f"{message['input_tokens']} in / {message['output_tokens']} out / "
        f"{message['thinking_tokens']} thinking tokens · "
        f"{format_cost(message['cost'])}"
    )


def mode_badge(mode, note=""):
    """Show a coloured badge with the mode's name and icon, e.g. [💡 Explain]."""
    style = MODE_STYLES[mode]
    st.badge(mode + note, icon=style["icon"], color=style["color"])


#Sidebar
with st.sidebar:
    st.header("Tutor mode")
    picked_mode = st.radio(
        "Choose a mode",
        MODES,
        captions=[MODE_DESCRIPTIONS[mode] for mode in MODES],
        label_visibility="collapsed",
    )
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

# Show the conversation so far 
for message in st.session_state.messages:
    with st.chat_message(message["role"], avatar=AVATARS[message["role"]]):
        if message["role"] == "assistant":
            mode_badge(message["mode"])
        st.markdown(message["content"])
        if message["role"] == "assistant":
            st.caption(usage_caption(message))

# Starter questions (only when the chat is empty)

starter_area = st.empty()
if not st.session_state.messages:
    with starter_area.container():
        st.write("**Not sure where to start? Try one of these:**")
        columns = st.columns(2)
        for number, question in enumerate(STARTER_QUESTIONS):
            # number % 2 alternates 0, 1, 0, 1 -> left column, right column
            if columns[number % 2].button(question, use_container_width=True):
                st.session_state.starter_question = question
                st.rerun()

# Handle a new message 
user_text = st.chat_input("Type your Python question or paste your code...")


if not user_text:
    user_text = st.session_state.pop("starter_question", None)

if user_text:
    starter_area.empty()  

    #  Save and show the student's message.
    st.session_state.messages.append({"role": "user", "content": user_text})
    with st.chat_message("user", avatar=AVATARS["user"]):
        st.markdown(user_text)

    #  Decide which mode answers.
    if picked_mode == "Auto":
        # Find the mode of the tutor's last reply .
        last_tutor_mode = None
        for old_message in reversed(st.session_state.messages):
            if old_message["role"] == "assistant":
                last_tutor_mode = old_message["mode"]
                break
        mode, reason = choose_mode(user_text, last_tutor_mode)
        mode_note = f" · auto: {reason}"
    else:
        mode = picked_mode
        mode_note = ""

    # 3. Ask Gemini, sending the whole history so it remembers context.
    
    usage = {}  
    with st.chat_message("assistant", avatar=AVATARS["assistant"]):
        mode_badge(mode, mode_note)
        try:
            reply = st.write_stream(
                stream_gemini(api_key, build_system_prompt(mode),
                              st.session_state.messages, usage)
            )
        except Exception as error:
            # Busy model, usage limit, bad key, no internet
            st.warning(friendly_error(error))
            
            st.session_state.messages.pop()
            st.stop()

        # 4. Work out the tokens and cost, and show them under the reply.
        model = usage.get("model", "unknown")
        input_tokens = usage.get("input_tokens", 0)
        output_tokens = usage.get("output_tokens", 0)
        thinking_tokens = usage.get("thinking_tokens", 0)
        cost = message_cost(model, input_tokens, output_tokens, thinking_tokens)
        tutor_message = {
            "role": "assistant", "content": reply, "mode": mode, "model": model,
            "input_tokens": input_tokens, "output_tokens": output_tokens,
            "thinking_tokens": thinking_tokens, "cost": cost,
        }
        st.caption(usage_caption(tutor_message))

    # 5. Save the reply  and log it.
    st.session_state.messages.append(tutor_message)
    log_message(mode, model, input_tokens, output_tokens, thinking_tokens, cost)


tutor_messages = [m for m in st.session_state.messages if m["role"] == "assistant"]

with st.sidebar:
    st.divider()
    st.header("Tokens and cost")
    col1, col2 = st.columns(2)
    col1.metric("Input tokens", sum(m["input_tokens"] for m in tutor_messages))
    col2.metric("Output tokens", sum(m["output_tokens"] for m in tutor_messages))
    col1.metric("Thinking tokens", sum(m["thinking_tokens"] for m in tutor_messages))
    col2.metric("Cost (paid tier)", format_cost(sum(m["cost"] for m in tutor_messages)))
    st.caption(
        "We use the free tier, so this costs $0. The cost is what it would be "
        "on Gemini's paid tier. Every message resends the whole chat, so "
        "input tokens grow as the conversation gets longer."
    )
