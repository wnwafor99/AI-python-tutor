
# Communication to Gemini API 

import time

from google import genai              
from google.genai import errors, types

# Models to try, in order. If the first is busy, we move on to the next.
#   gemini-3.5-flash  - main model
#   gemini-3.5-flash-lite  - backup
#   gemini-3.8-flash 
MODELS = ["gemini-3.5-flash", "gemini-3.5-flash-lite"]

# Error codes 
RETRYABLE_CODES = [429, 500, 503, 504]

# time  for Gemini to send something before giving up on one try

TIMEOUT_MS = 20_000


def stream_gemini(api_key, system_prompt, history, usage):
    """
    Send the conversation to Gemini and YIELD the reply piece by piece.

    api_key       -> your secret Gemini API key (a string)
    system_prompt -> the hidden instructions from prompts.py
    history       -> a list of messages, for example:
                     [{"role": "user", "content": "What is a loop?"},
                      {"role": "assistant", "content": "A loop repeats..."}]
    usage         -> an empty dictionary. When the reply is finished we fill
                     it in with the token counts and the model that answered:
                     {"input_tokens": 198, "output_tokens": 31,
                      "thinking_tokens": 120, "model": "..."}

    "yield" makes this a GENERATOR: a function that hands back values one at a
    time. Streamlit's st.write_stream() reads them and shows each one.
    """

    #  Create a client
    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(timeout=TIMEOUT_MS),
    )

    # Convert our history into the format Gemini expects.
   
    contents = []
    for message in history:
        if message["role"] == "assistant":
            role = "model"
        else:
            role = "user"
        contents.append({"role": role, "parts": [{"text": message["content"]}]})

    #  Settings for the request.
    
    config = types.GenerateContentConfig(
        system_instruction=system_prompt,
        thinking_config=types.ThinkingConfig(thinking_level="LOW"),
    )

    #  Try each model
    last_error = None
    for model in MODELS:
        for attempt in [1, 2]:
            sent_any_text = False
            try:
                stream = client.models.generate_content_stream(
                    model=model, contents=contents, config=config
                )
                for chunk in stream:
                    
                    if chunk.usage_metadata:
                        usage["input_tokens"] = chunk.usage_metadata.prompt_token_count or 0
                        usage["output_tokens"] = chunk.usage_metadata.candidates_token_count or 0
                       
                        usage["thinking_tokens"] = chunk.usage_metadata.thoughts_token_count or 0
                    if chunk.text:
                        sent_any_text = True
                        yield chunk.text
                usage["model"] = model
                return  # success: stop here

            except errors.APIError as error:
                last_error = error
                
                if sent_any_text or error.code not in RETRYABLE_CODES:
                    raise
               
                if attempt == 1:
                    time.sleep(2)

            except Exception as error:
                # Timeouts and network problems are not APIErrors.
                last_error = error
                if sent_any_text or not is_timeout(error):
                    raise
               
                break

    # Every model and every attempt failed.
    raise last_error


def count_tokens(api_key, text):
    """
    Ask Gemini how many tokens a piece of text is. Used by the
    "How text becomes tokens" demo. This is free: it doesn't generate text.
    """
    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(timeout=TIMEOUT_MS),
    )
    result = client.models.count_tokens(model=MODELS[0], contents=text)
    return result.total_tokens


def is_timeout(error):
    """True if the error means 'Gemini took too long to answer'."""
    return "timeout" in type(error).__name__.lower() or "timed out" in str(error).lower()


def friendly_error(error):
    """Turn a technical error into a short message for the student."""
    code = getattr(error, "code", None) 
    if code == 503:
        return ("Gemini is very busy right now.  Please wait a minute "
                "and send your question again.")
    if code == 429:
        return ("We've hit the free usage limit for now. Please wait a "
                "minute and try again.")
    if code in (400, 401, 403):
        return ("Gemini didn't accept the API key. Check the key in "
                ".streamlit/secrets.toml.")
    if code == 404:
        return "That Gemini model wasn't found. Check the MODELS list in llm.py."
    if is_timeout(error):
        return "Gemini took too long to answer. Please try again."
    return f"Sorry, something went wrong talking to Gemini:\n\n`{error}`"
