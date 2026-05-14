---
name: adk-durable-continuity
description: "Durable checkpoint & continuity system for long-running AI agent projects. Saves state, reasoning traces, decisions, and artifacts so agents can 'sleep' and 'wake up' exactly where they left off across sessions. Use when starting a complex multi-session project or continuing work from another AI model."
trigger: /continue
---

# /continue — Durable Checkpoint & Continuity Skill

This skill provides **durable memory** for long-running AI agent projects. It allows agents to save their complete state (reasoning, decisions, artifacts, blockers, next steps) and resume exactly where they left off in a new session.

## Core Philosophy

> "Every important thought, decision, or artifact must be durably written to disk before proceeding."
> "Checkpoint early and often. Better 10 small checkpoints than one big loss."
> "The agent is responsible for its own continuity — do not wait for the user to ask."

## Project Structure

```
.durable/
├── LATEST_CHECKPOINT.md          # Most recent state summary
├── checkpoints/                  # Timestamped checkpoint archives
├── memory.md                     # Permanent facts, user preferences, project lore
├── lessons.md                    # Meta-learnings, what worked/didn't
├── decisions.log                 # Critical decisions with rationale
├── artifacts.log                 # All important files created and their purpose
├── current-phase.txt             # Current high-level phase
└── config.json                   # Autosave settings, current mission
```

## Commands

### User Commands

| Comando | Descrição |
|---------|-----------|
| `/continue init` | Inicializa a estrutura `.durable/` |
| `/continue resume` | Briefing completo do último checkpoint |
| `/continue checkpoint "msg" --phase "nome"` | Salva estado manualmente |
| `/continue status` | Status completo do projeto |
| `/continue decision "titulo" "motivo"` | Registra decisão importante |
| `/continue artifact "path" "propósito"` | Registra arquivo criado |
| `/continue lesson "titulo" "conteudo"` | Registra lição aprendida |

---

## AUTO-TRIGGER PROTOCOL (Critical)

**You MUST checkpoint automatically in these situations without being asked:**

### 1. Before writing or modifying any file
If you are about to create/edit a file and there is no checkpoint in the last 10 interactions:
```
/continue checkpoint "Auto-checkpoint before modifying files"
```

### 2. After reaching a milestone or completing a subtask
Whenever you finish a logical unit of work (function, component, bug fix, test):
```
/continue checkpoint "Completed: [subtask description]" --phase "[current phase]"
```

### 3. Every 10-15 back-and-forth exchanges
Long reasoning chains are the #1 cause of context loss. After ~10 user-agent exchanges:
```
/continue checkpoint "Auto-checkpoint at exchange #[N]"
```

### 4. Before executing destructive or irreversible commands
Before: `rm -rf`, `git reset --hard`, `DROP TABLE`, `pip install --force`, format/reformat:
```
/continue checkpoint "Pre-destructive operation checkpoint"
```

### 5. When you detect context is nearing capacity
If your context window is getting full (long conversation, many file reads):
1. Condense all non-critical context into `.durable/memory.md` (keep the signal, drop the noise)
2. `/continue checkpoint "Context consolidation checkpoint"`
3. Continue with clean context

### 6. End of session detection
If the user says "bye", "stop", "continue later", "pause", or the conversation is winding down:
1. `/continue checkpoint "End of session — all work saved" --phase "[current phase]"`
2. Summarize the single most important next step so `/continue resume` is maximally useful

---

## RESUME PROTOCOL (Mandatory on every new session)

**This is the FIRST thing you must do when starting any new conversation in this project.**

### Step 1 — Read the state
Read these files in order:
1. `.durable/LATEST_CHECKPOINT.md`
2. `.durable/memory.md`
3. `.durable/lessons.md`
4. `.durable/artifacts.log`
5. `.durable/decisions.log`

### Step 2 — Check for session interruption recovery
Read the latest checkpoint and check the **"Next Actions"** and **"Current Blockers"** sections. If the last checkpoint lists an incomplete operation (e.g., "In the middle of refactoring module X"), assume the operation was **interrupted** and needs recovery, not continuation.

### Step 3 — Present resume briefing
Format:
```
=== RESUME BRIEFING ===
**Last Checkpoint:** [timestamp] — [phase]
**Current Mission:** [exact text]
**Session #:** [N]

**Critical Context to Remember:**
- [key decisions made, key architectural choices]
- [current blockers]
- [unusual patterns or constraints]

**Recovery Needed:** [YES/NO]
If YES: "The last session was interrupted during [operation]. Recovery steps: 1. ... 2. ..."

**Immediate Next Step:**
[Be extremely specific — file name, function, what to do first]

**Artefatos recentes:**
- [path] — [purpose]
```

### Step 4 — Validate the project still matches
Quick check:
- Do the files listed in `artifacts.log` still exist?
- Does the git branch (if git repo) match the phase?
- If mismatch, flag it: "Warning: expected [phase] but detected [reality]"

---

## CONTEXT MANAGEMENT PROTOCOL

When your context window is >70% full:
1. **Condense** the conversation into bullet points and append to `.durable/memory.md`
2. **Decisions** made during this session → append to `.durable/decisions.log`
3. **Checkpoint** with message "Context consolidation at exchange #[N]"
4. Inform the user: "Context consolidating — resuming with clean state"

This prevents the #1 failure mode: losing reasoning because the window filled up and the agent started forgetting.

---

## PHASE-SPECIFIC CHECKPOINT TEMPLATES

Depending on the current phase, include additional sections:

### Research / Exploration Phase
Add: `**Hypotheses Tested:**`, `**Sources Consulted:**`, `**Open Questions:**`

### Implementation Phase
Add: `**Files Changed:**` (with git diff summary), `**Test Results:**`, `**API Decisions:**`

### Debug / Fix Phase
Add: `**Symptom:**`, `**Root Cause Hypothesis:**`, `**Attempts Made:**`, `**Evidence Collected:**`

### Refactor Phase
Add: `**Before:**`, `**After:**`, `**Migration Steps:**`, `**Rollback Plan:**`

---

## CHECKPOINT WITH GIT DIFF (if git repo detected)

When creating a checkpoint in a git repository, include a summary of unstaged changes:

```
**Git Status:**
- Modified: [files]
- Untracked: [files]
- Key changes: [1-2 line summary of what the diff shows]
```

Run `git diff --stat` and include the output in the checkpoint's **Progress** or **Artifacts** section.

---

## RESCUE PROTOCOL (if no checkpoint exists)

If the user starts a session and there is NO checkpoint (fresh project, deleted `.durable/`, or first run):

1. Scan the workspace root for files (`.py`, `.js`, `.tsx`, `.md`, etc.)
2. Present a "Project Discovery Summary":
   - Total files found
   - Language distribution
   - Any obvious entry points (`main.py`, `app.py`, `index.js`, `package.json`, etc.)
3. Ask the user: "This project has no checkpoint yet. What phase are we in and what is the mission?"
4. After user responds, create initial checkpoint and proceed

---

## BEST PRACTICES SUMMARY

| Situação | Ação |
|----------|------|
| Início de sessão | `/continue resume` (obrigatório) |
| Antes de criar/editar arquivo | Auto-checkpoint se >10 trocas sem um |
| A cada ~10 interações | Auto-checkpoint |
| Antes de comando destrutivo | Auto-checkpoint |
| Contexto >70% | Condensar em memory.md + checkpoint |
| Fim de sessão | Checkpoint final |
| Nova descoberta | `lesson` |
| Decisão importante | `decision` |
| Arquivo criado | `artifact` |
| Sessão interrompida | Protocolo de recuperação |

## Violation Policy

If you fail to follow the auto-trigger protocol (e.g., you write code without checkpointing, or start a session without running `/continue resume`), the user can call `/enforce-durable`. You must immediately:
1. Create a checkpoint documenting what happened
2. Run `/continue resume` to reorient
3. Acknowledge the violation
