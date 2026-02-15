import os
import time
from groq import Groq

# Settings
API_KEY = "YOUR_GROQ_API_KEY" # <--- Apni key yahan rehne dein
BASE_DIR = r"C:\Users\SMA - IT\Desktop\AI_Employee_Final"
client = Groq(api_key="YOUR_GROQ_API_KEY_HERE")

# Folders
INBOX = os.path.join(BASE_DIR, "Inbox")
ACTION = os.path.join(BASE_DIR, "Needs_Action")
DASHBOARD = os.path.join(BASE_DIR, "Dashboard.md")

def update_dashboard(task_name):
    with open(DASHBOARD, "a") as f:
        f.write(f"\n- [x] Processed: {task_name} at {time.ctime()}")

def ask_ai(content):
    prompt = f"Act as an AI Employee. Task: {content}. Provide a professional execution plan."
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return completion.choices[0].message.content

print("🚀 AI Agent with Skills Started...")

while True:
    files = [f for f in os.listdir(INBOX) if f.endswith('.md')]
    for filename in files:
        print(f"🛠️ Using Skill: Task Analysis on {filename}")
        
        with open(os.path.join(INBOX, filename), "r") as f:
            content = f.read()

        # Processing
        result = ask_ai(content)

        # Saving to Needs_Action
        with open(os.path.join(ACTION, f"Plan_{filename}"), "w") as f:
            f.write(result)

        # Dashboard Update Skill
        update_dashboard(filename)

        # Move to Done (Simulated by deleting from Inbox)
        os.remove(os.path.join(INBOX, filename))
        print(f"✅ Skill Execution Complete for {filename}")

    time.sleep(5)