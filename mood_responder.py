# mood_responder.py
"""
Emoji Mood Responder
Simple CLI tool that reads a user's mood and responds with an emoji + message.
Works without external packages; optionally uses `emoji` and `colorama` if installed.
"""

import sys
import random

# Try to import optional modules; fall back if not available
use_emoji_module = False
use_color = False
try:
    import emoji as _emoji  #import emoji
    use_emoji_module = True
except Exception:
    use_emoji_module = False

try:
    from colorama import init as _colorama_init, Fore, Style  # import colorama
    _colorama_init(autoreset=True)
    use_color = True
except Exception:
    use_color = False

def colored(text, color_name="GREEN"):
    """Simple wrapper to color text if colorama is available."""
    if not use_color:
        return text
    color = getattr(Fore, color_name.upper(), Fore.GREEN)
    return f"{color}{text}{Style.RESET_ALL}"

# Dictionary of moods
# Each key maps to: (emoji_unicode_or_alias, response_message, optional_color)
mood_map = {
    "happy": ("🙂", "That's great to hear! Keep smiling 😊", "GREEN"),
    "joy": ("🙂", "That's great to hear! Keep smiling 😊", "GREEN"),
    "glad": ("🙂", "That's great to hear! Keep smiling 😊", "GREEN"),
    "sad": ("😔", "Cheer up! Here's a virtual hug 🤗", "BLUE"),
    "down": ("😔", "Cheer up! Here's a virtual hug 🤗", "BLUE"),
    "angry": ("😡", "Take a deep breath. It will pass — you've got this.", "RED"),
    "mad": ("😡", "Take a deep breath. It will pass — you've got this.", "RED"),
    "tired": ("😴", "Rest well! A short break or nap might help.", "CYAN"),
    "sleepy": ("😴", "Rest well! A short break or nap might help.", "CYAN"),
    "excited": ("🥳", "Let’s celebrate! What's making you excited?", "MAGENTA"),
    "thrilled": ("🥳", "Let’s celebrate! What's making you excited?", "MAGENTA"),
    "anxious": ("😟", "Take slow breaths. You're not alone — small steps help.", "YELLOW"),
    "stressed": ("😟", "Take slow breaths. You're not alone — small steps help.", "YELLOW"),
    "bored": ("😐", "Maybe try a quick walk or something new to change the mood.", "WHITE"),
}

# Fallback reply for the unknown moods
fallback_responses = [
    ("🤔", "I see — tell me more about how you feel."),
    ("🙂", "Thanks for sharing — hope your day gets better!"),
    ("🤗", "Sending a virtual hug."),
    ("🌟", "Keep going — small steps make a difference."),
]

def render_emoji(emoji_text):
    """
    If emoji module is available, use emojize on common aliases.
    Otherwise return the unicode emoji_text directly.
    """
    if use_emoji_module:
        # If the string is a short alias like ':smile:' you'd convert; we already pass unicode, so just return.
        try:
            return _emoji.emojize(emoji_text, language="alias")
        except Exception:
            return emoji_text
    return emoji_text

def find_mood_in_text(text):
    """
    Return the first matching mood key found in text (based on keywords in mood_map).
    If none found, return None.
    """
    text = text.lower()
    for key in mood_map.keys():
        if key in text:
            return key
    return None

def respond_to_mood(user_text):
    key = find_mood_in_text(user_text)
    if key:
        emoji_raw, message, color = mood_map[key]
        emoji_rendered = render_emoji(emoji_raw)
        msg = f"{emoji_rendered}  {message}"
        if use_color:
            return colored(msg, color)
        return msg
    else:
        emoji_raw, message = random.choice(fallback_responses)
        emoji_rendered = render_emoji(emoji_raw)
        if use_color:
            return colored(f"{emoji_rendered}  {message}", "WHITE")
        return f"{emoji_rendered}  {message}"

def main():
    banner = "Emoji Mood Responder — type how you feel, or 'exit' to quit."
    print(colored(banner, "MAGENTA") if use_color else banner)

    while True:
        try:
            user = input("\nHow are you feeling? ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye — take care!")
            sys.exit(0)

        if not user:
            print(colored("You didn't type anything — try a word like 'happy' or 'sad'.", "YELLOW") if use_color else "You didn't type anything — try a word like 'happy' or 'sad'.")
            continue

        if user.lower() in ("exit", "quit", "q"):
            print(colored("Bye! Hope you feel great soon. 👋", "CYAN") if use_color else "Bye! Hope you feel great soon. 👋")
            break

        response = respond_to_mood(user)
        print(response)

if __name__ == "__main__":
    main()
