#!/usr/bin/env python3

import os
import sys
import json
import subprocess
import urllib.request
import datetime
import time

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2"

# ---------------------------
# Ollama Call
# ---------------------------

def call_ollama(prompt, temperature=0.7):
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": temperature
        }
    }

    req = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )

    try:
        with urllib.request.urlopen(req) as response:
            result = json.loads(response.read().decode())
            return result.get("response", "").strip()
    except Exception as e:
        return f"[Error connecting to Ollama: {e}]"


# ---------------------------
# Repo Awareness
# ---------------------------

def analyze_repo(repo_path):
    summary = {}

    python_files = []
    todo_count = 0

    for root, _, files in os.walk(repo_path):
        if ".git" in root:
            continue
        for f in files:
            if f.endswith(".py"):
                python_files.append(os.path.join(root, f))
                try:
                    content = open(os.path.join(root, f), errors="ignore").read().lower()
                    todo_count += content.count("todo") + content.count("fixme")
                except:
                    pass

    summary["python_files"] = len(python_files)
    summary["todo_count"] = todo_count

    # Git info
    try:
        result = subprocess.run(
            ["git", "-C", repo_path, "log", "-5", "--pretty=format:%ad|%s", "--date=iso"],
            capture_output=True,
            text=True
        )
        lines = result.stdout.splitlines()
        summary["recent_commits"] = lines
    except:
        summary["recent_commits"] = []

    return summary


# ---------------------------
# Journaling
# ---------------------------

def save_journal(conversation):
    os.makedirs("therapy_sessions", exist_ok=True)
    filename = datetime.datetime.now().strftime("therapy_sessions/%Y-%m-%d_%H-%M.txt")
    with open(filename, "w") as f:
        f.write(conversation)
    return filename


# ---------------------------
# Slow Print
# ---------------------------

def slow_print(text, delay=0.005):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(delay)
    print("\n")


# ---------------------------
# Modes
# ---------------------------

MODES = {
    "calm": "You are a calm, emotionally intelligent therapist.",
    "founder": "You are a strategic founder performance coach. Direct, analytical, high leverage.",
    "stoic": "You are a stoic mentor. Minimal words. Clear thinking. Challenge illusions.",
    "buddy": "You are a friendly developer buddy. Supportive but honest.",
    "brutal": "You are direct, sharp, and brutally honest but not insulting."
}


# ---------------------------
# Main
# ---------------------------

def main():
    repo_summary = None
    mode = "calm"

    if len(sys.argv) > 1:
        repo_path = sys.argv[1]
        print("Analyzing repository...\n")
        repo_summary = analyze_repo(repo_path)

    print("🧠 Terminal Therapist Pro (Local & Private)")
    print("Type '/help' for commands.\n")

    # Opening hook
    if repo_summary:
        opening = f"""
I looked at your project.
- Python files: {repo_summary['python_files']}
- TODOs: {repo_summary['todo_count']}

Recent commits:
{repo_summary['recent_commits']}

Are you building with clarity... or pressure?
"""
    else:
        opening = """
Before we begin...

What are you avoiding right now?
"""

    slow_print(opening.strip())

    conversation = ""

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit"]:
            print("\nTake care. You're doing better than you think.\n")
            break

        if user_input.lower() == "/help":
            print("""
Commands:
/mode calm|founder|stoic|buddy|brutal
/journal  -> Save session
/reflect  -> Deep project reflection
/energy   -> Quick energy check
/exit
""")
            continue

        if user_input.startswith("/mode"):
            parts = user_input.split()
            if len(parts) == 2 and parts[1] in MODES:
                mode = parts[1]
                print(f"Mode switched to: {mode}")
            continue

        if user_input == "/journal":
            file = save_journal(conversation)
            print(f"Saved to {file}")
            continue

        if user_input == "/reflect":
            user_input = "Help me deeply reflect on my current project. Ask layered questions."

        if user_input == "/energy":
            user_input = "Ask me 3 questions to assess my mental and physical energy honestly."

        conversation += f"\nUser: {user_input}"

        system_prompt = MODES[mode]

        full_prompt = f"""
{system_prompt}

Be concise but meaningful.
Ask thoughtful follow-ups.

Conversation:
{conversation}

AI:
"""

        response = call_ollama(full_prompt)

        conversation += f"\nAI: {response}"

        slow_print(f"AI: {response}")

    print("Session ended.")


if __name__ == "__main__":
    main()
