import pyautogui
import pyperclip
import time
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
        api_key=os.getenv("OPENAI_API_KEY")
    )   

# Give yourself time to switch to the target window
time.sleep(2)

# Click the icon
pyautogui.click(1025, 1033)

# Wait for UI to respond
time.sleep(1)

# Select text by dragging
pyautogui.moveTo(679, 211)
pyautogui.dragTo(1800, 930, duration=1, button='left')

# Small delay
time.sleep(0.5)

# Copy selected text
pyautogui.hotkey('ctrl', 'c')

# Wait for clipboard update
time.sleep(0.5)
pyautogui.click(1866, 335)

# Get clipboard contents
chat_history = pyperclip.paste()

print("Copied Text:")
print(chat_history)


completion = client.responses.create(
    model="gpt-5.5",
    input=[
        {
            "role": "system",
            "content": "You are person named Mudit who speaks hindi as well as english. You are from India and you are a coder. You analyze chat history and respond like Mudit. Output should be the next chat response as Mudit and be respectfull and gentle with everyone."
        },
        {
            "role": "user",
            "content": chat_history
        }
    ]
)

response = completion.output_text
pyperclip.copy(response)

print("AI Response:")
print(response)

#Step 5: Click at coordinates (908, 953)
pyautogui.click(825, 953)
time.sleep(0.5)

#Step 6: Paste the text
pyautogui.hotkey('ctrl', 'v')
time.sleep(0.5)

#Step 7: Press Enter to send the message
pyautogui.press('enter')