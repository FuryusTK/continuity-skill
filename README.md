# ADK Durable Checkpoint & Continuity Skill

**Skill Name:** `adk-durable-continuity`

This skill equips your coding agent (in Antigravity, Cursor, Claude Code, VS Code + Continue.dev, etc.) with best practices for **long-running, durable agents** using checkpoints and persistent memory.

## The Problem It Solves

When building complex, multi-day agent projects:
- Sessions end (credits, rate limits, context window, time)
- You lose the full reasoning history and current state
- Restarting from scratch is expensive and error-prone

This skill creates **"durable memory"** through systematic checkpointing, allowing agents (and you) to "sleep" and resume **exactly** where they left off.

## Core Philosophy

> "Every important thought, decision, or artifact must be durably written to disk before proceeding."

## Installation

### Via skills (recommended)
```bash
npx skills add YOUR_USERNAME/adk-durable-continuity
```
(or fork this repo and publish)

### Manual (for Antigravity / Cursor / etc.)
1. Copy the contents of `rules/` or the main instruction file into your IDE's rules/custom instructions.
2. Or place `DURABLE_CHECKPOINT_RULES.md` in `.cursor/rules/`, `.claude/` or equivalent.

## Core Commands (Slash Commands)

Your agent should recognize and proactively use these:

### `/checkpoint [message]`
- Saves complete current state to `.durable/checkpoints/`
- Updates `.durable/LATEST_CHECKPOINT.md`
- Includes summary of progress, decisions, artifacts, blockers, next steps.
- **Always call this before long operations or end of session.**

### `/resume`
- Reads the latest checkpoint and provides a concise briefing.
- Agent must start every new session with this.

### `/log-lesson "title" "content"`
- Appends permanent lessons learned to `.durable/lessons.md`

### `/log-decision "title"`
- Logs a critical reasoning step with full context.

### `/status`
- Prints current project status from latest checkpoint.

### `/autosave on|off|remind`
- Configures automatic checkpointing behavior.

## Project Structure Created

```
.durable/
├── LATEST_CHECKPOINT.md          # Symlink-like latest state (always updated)
├── checkpoints/
│   ├── checkpoint_2026-05-15_143022.md
│   └── ...
├── memory.md                     # Long-term project knowledge, facts, user preferences
├── lessons.md                    # What we've learned (meta-cognition)
├── artifacts.log                 # List of all generated files with purpose
├── decisions.log                 # Important decisions and their rationale
└── config.json                   # Autosave settings, current phase, etc.
```

## How to Use This Skill

When you (or your agent) start a new complex agent project:

1. Ask the coding agent: **"Initialize durable continuity for this project using the adk-durable-continuity skill"**

2. The agent will create the `.durable/` structure and an initial checkpoint.

3. For any complex task: "Implement feature X with durable checkpointing enabled."

The agent will automatically:
- Checkpoint before major changes
- Maintain the memory files
- Provide excellent resume briefings on new sessions

---

This skill is inspired by ADK best practices, LangGraph checkpointers, and successful long-running agent projects (like the CCGS Technica Edition).

**Created for Google Antigravity + ADK users.**
