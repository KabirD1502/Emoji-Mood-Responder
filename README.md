 Emoji Mood Responder


Project Overview

The "Emoji Mood Responder" is a simple and fun Python project that asks users about their mood and responds with a matching emoji and friendly message.  
It helps beginners understand how Python can be used for interactive programs using input, conditions, and loops.  

⚙️ Features

✅ Asks the user how they are feeling  
✅ Detects mood keywords like happy, sad, angry, tired, excited etc  
✅ Responds with a related emoji and message 
✅ Keeps running until the user types **exit**  
✅ Handles unexpected inputs gracefully  
✅ Uses optional colors (using `colorama`) and emojis (using `emoji` module)

-------------------------------------------------------------------------------------------------------------------

💻 Example Output
(venv) PS C:\emoji-mood-responder> python mood_responder.py

How are you feeling? Tired
😴  Rest well! A short break or nap might help.

How are you feeling? Good
🤔  I see — tell me more about how you feel.

How are you feeling? Tired
😴  Rest well! A short break or nap might help.

How are you feeling? Good
🤔  I see — tell me more about how you feel.

How are you feeling? Sad
😔  Cheer up! Here's a virtual hug 🤗

How are you feeling? Thaks
🤗  Sending a virtual hug.


-------------------------------------------------------------------------------------------------------------------

## Concepts Used

- Input and Output (`input()`, `print()`)  
- Conditional Statements (`if`, `elif`, `else`)  
- String Handling (`.lower()`, `.strip()`)  
- Dictionaries (for mapping moods to emojis)  
- Loops (`while`)  
- Optional Module Usage (`emoji`, `colorama`)  


## Tools & Modules

- Language: Python 3  
- Editor: VS Code  
- Modules Used (Optional):
  - `emoji` → for emoji display  
  - `colorama` → for colorful text output  


## 🪶 Installation (Optional)

If you want to use emojis and colors, install the extra modules using:

```bash
pip install emoji colorama

## To run the project 
python emoji_mood_responder.py"



