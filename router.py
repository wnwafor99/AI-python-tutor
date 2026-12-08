
import re


DEBUG_WORDS = ["error", "why", "wrong", "fix", "bug", "doesn't work",
               "doesnt work", "not working", "broken", "crash"]


EXERCISE_WORDS = ["exercise", "practice", "quiz", "challenge",
                  "give me a problem", "another problem", "test me"]

EXAMPLE_WORDS = ["example", "show me", "demo", "sample code"]


CODE_STARTS = ("def ", "for ", "while ", "if ", "elif ", "else:", "print(",
               "return", "import ", "from ", "class ", "try:", "except")


def looks_like_code(text):
    """Return True if the text seems to contain Python code."""
    
    if "```" in text:
        return True
    for line in text.splitlines():
        line = line.strip()
        if line.startswith(CODE_STARTS):
            return True
        # An assignment like "x = 5" or "total += n"
        if re.match(r"^[A-Za-z_]\w*\s*(=|\+=|-=)\s*\S", line):
            return True
   
    if re.search(r"\w\(\s*[\"'\w]", text):
        return True
    return False


def mentions_python_error(text):
    """Return True if the text names a Python error, like 'NameError'."""
    return re.search(r"\b[A-Z][a-zA-Z]*Error\b|Traceback", text) is not None


def contains_any(text, words):
    """Return True if any of the words appear in the text."""
    return any(word in text for word in words)


def choose_mode(user_text, last_tutor_mode=None):
    """
    Pick a tutoring mode for a message.

    user_text        -> what the student typed
    last_tutor_mode  -> the mode of the tutor's previous reply (or None)

    Returns two things: the mode name, and a short reason (shown in the app
    so students can see WHY a mode was picked).
    """
    
    text = user_text.lower().replace("’", "'")
    has_code = looks_like_code(user_text)

   
    if has_code and contains_any(text, DEBUG_WORDS):
        return "Debug", "found code plus a word like 'error' or 'why'"
    if mentions_python_error(user_text):
        return "Debug", "found a Python error message"

   
    if contains_any(text, EXERCISE_WORDS):
        return "Exercise", "asked for practice"


    if contains_any(text, EXAMPLE_WORDS):
        return "Example", "asked for an example"

    
    if last_tutor_mode == "Exercise":
        return "Feedback", "replying to the exercise just given"

    if last_tutor_mode == "Explain" and has_code:
        return "Feedback", "sent code after a practice task"


    return "Explain", "a general question"
