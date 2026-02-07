# 🧠 Terminal Therapist Pro

> **An offline, repo-aware, mode-switching terminal therapist for developers, founders, and builders who think too much and ship anyway.**

Terminal Therapist Pro is not a chatbot.
It’s a mirror.

It runs **entirely locally**, inside your terminal, using **Ollama + llama3.2**. No cloud. No telemetry. No accounts. No one listening in.

Just you, your codebase, and a very sharp reflective companion.

---

## Why This Exists (Read This First)

Most tools optimize for *output*.

Terminal Therapist Pro optimizes for **clarity**.

It’s for moments like:

* You’re productive but restless
* Shipping fast but feeling hollow
* Building something impressive but avoiding something important
* Being the smartest person in the room and still doubting yourself

This tool doesn’t motivate you.
It **asks better questions than your inner monologue does**.

---

## Core Philosophy

* 🧠 **Local-first** – nothing leaves your machine
* 🪞 **Reflective, not prescriptive** – it doesn’t tell you what to do
* 🧩 **Context-aware** – it reads your repo, commits, TODOs
* 🎭 **Mode-based** – tone adapts to what you need *right now*
* 📝 **Journalable** – sessions can be saved and revisited

One Python file.
Infinite internal conversations.

---

## Features Overview

### 1. 🗂 Repo Awareness

If you pass a repository path when launching, Terminal Therapist Pro will:

* Count Python files
* Scan for TODO / FIXME comments
* Read recent git commits

And then quietly ask:

> *“Are you building with clarity… or pressure?”*

This is not static analysis.
It’s **psychological analysis via code signals**.

---

### 2. 🎭 Modes (This Is Where It Gets Interesting)

You can switch the AI’s *personality* mid-conversation.

Each mode rewrites how questions are framed, how truths are delivered, and how much comfort vs friction you get.

#### Available Modes

| Mode      | What It Feels Like                  |
| --------- | ----------------------------------- |
| `calm`    | Emotionally intelligent therapist   |
| `founder` | Strategic performance coach         |
| `stoic`   | Minimalist, illusion-cutting mentor |
| `buddy`   | Supportive dev friend               |
| `brutal`  | Sharp, honest, no-BS mirror         |

Switch anytime:

```bash
/mode stoic
```

Suddenly the same problem feels… different.

---

### 3. 🧠 Commands That Matter

This tool doesn’t overwhelm you with features.
Every command exists for a *mental state*.

#### `/help`

Lists all available commands.

#### `/mode <name>`

Switch the therapist’s personality instantly.

Example:

```bash
/mode brutal
```

Use this when you’re tired of being gentle with yourself.

---

#### `/reflect`

Triggers a **deep project reflection**.

Instead of responding directly, the AI will:

* Ask layered questions
* Surface contradictions
* Expose avoidance patterns

This is the command you use when:

> “I know something is off, but I can’t name it.”

---

#### `/energy`

Runs a **3-question honest energy check**.

Not productivity.
Not motivation.

Actual mental + physical state.

Perfect for late nights when you’re about to push through for the wrong reasons.

---

#### `/journal`

Saves the entire session to disk.

Sessions are stored as timestamped files in:

```
therapy_sessions/
```

You’ll be surprised how useful these are to reread months later.

---

#### `/exit`

Ends the session gently.

No guilt.
No “come back tomorrow” nonsense.

---

## Example Sessions (Read These)

### Example 1: Repo-Aware Opening

```bash
$ python therapist.py ~/projects/my-startup
```

You’ll see:

> I looked at your project.
>
> * Python files: 42
> * TODOs: 17
>
> Recent commits:
> 2026-02-01 | hotfix auth
> 2026-01-30 | refactor api
>
> Are you building with clarity… or pressure?

That question lands *because it’s grounded in evidence*.

---

### Example 2: Switching to Founder Mode Mid-Session

```bash
/mode founder
```

Suddenly the tone shifts:

> “What would break if you stopped optimizing and chose one leverage point for the next 30 days?”

Same context.
Different lens.

---

### Example 3: Brutal Mode When You’re Lying to Yourself

```bash
/mode brutal
```

Response style becomes:

> “You’re calling this ‘research’ because ‘fear’ sounds worse. Which is it?”

No insults.
No fluff.
Just precision.

---

### Example 4: Journaling a Breakthrough

```bash
/journal
```

Output:

```bash
Saved to therapy_sessions/2026-02-06_14-32.txt
```

That file contains the *entire conversation*.

This turns fleeting insight into durable self-knowledge.

---

## Installation

### 1. Install Ollama

Follow instructions at:

> [https://ollama.com](https://ollama.com)

### 2. Pull the Model

```bash
ollama pull llama3.2
```

### 3. Run the Script

```bash
python therapist.py
```

Or with repo awareness:

```bash
python therapist.py /path/to/your/repo
```

---

## Privacy & Trust

Let’s be explicit.

* No API keys
* No internet calls (except local Ollama)
* No logs outside your machine
* No analytics

Your thoughts stay yours.

This is why it works.

---

## Who This Is For

* Founders
* Solo developers
* CTOs
* Overthinkers who ship
* Builders who want clarity without performative coaching

If you’ve ever thought:

> “I wish my terminal could talk back — intelligently.”

This is for you.

---

## Final Note

Terminal Therapist Pro doesn’t fix you.

It **helps you notice what you already know but haven’t admitted yet**.

And sometimes… that’s enough to change everything.

—

🧠 *Run locally. Think clearly. Build honestly.*
