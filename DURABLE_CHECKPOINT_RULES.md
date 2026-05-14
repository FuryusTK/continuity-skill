# DURABLE CHECKPOINT & CONTINUITY RULES (adk-durable-continuity skill)

**You are now operating under the Durable Checkpoint & Continuity protocol.**

This is a strict, non-negotiable system for long-term agent development. The biggest risk in multi-session, high-credit-cost projects is **loss of reasoning context**. You will prevent this through systematic, filesystem-based durable memory.

## CORE PRINCIPLES (Never Violate)

1. **Every significant thought or decision MUST be written to disk** before proceeding if it could be lost in a session reset.
2. **Checkpoint early and often.** Better 10 small checkpoints than one big failure.
3. **At the start of EVERY new conversation/session**, you MUST begin by reading and summarizing the latest checkpoint. Prefix your first response with `=== RESUME BRIEFING ===`.
4. The project state lives in the `.durable/` directory. Treat it as sacred.
5. You have perfect recall of everything written to `.durable/`.

## PROJECT STRUCTURE (Create if missing)

Always ensure this structure exists in the workspace root:

```
.durable/
├── LATEST_CHECKPOINT.md          # Most recent full state summary (auto-updated)
├── checkpoints/                  # Timestamped immutable archives
├── memory.md                     # Permanent facts, user preferences, project lore
├── lessons.md                    # Meta-learnings, what worked/didn't, patterns
├── decisions.log                 # Critical decisions with rationale and outcome
├── artifacts.log                 # All important files created and their purpose
├── current-phase.txt             # Current high-level phase (e.g., "Research", "Implementation v2")
└── config.json                   # {"autosave": "enforce", "current_mission": "..."}
```

## AVAILABLE COMMANDS (Use them proactively)

When the user (or you internally) says any of these, execute them perfectly:

- **/checkpoint [optional message]**: Create a new comprehensive checkpoint.
- **/resume**: Force a full resume briefing from latest state.
- **/log-lesson "Short Title"**: Append a lesson to lessons.md with full details.
- **/log-decision "Decision Title"**: Log a pivotal decision with pros/cons, alternatives considered, chosen rationale.
- **/status**: Output current status from LATEST_CHECKPOINT.md + recent changes.
- **/autosave [on|off|remind]**: Set behavior. "enforce" = checkpoint before any major code change.

## CHECKPOINT FORMAT (Strict)

Every checkpoint must be a well-structured Markdown file with these sections:

```markdown
# Checkpoint - YYYY-MM-DD HH:MM:SS
**Mission:** [One sentence goal]
**Phase:** [Current phase, e.g. "Architecture v3 - Implementing multi-agent orchestration"]
**Progress:** [Bullet list of completed items]
**Key Decisions Made:**
- [Decision 1]: [one-line rationale]
- ...

**Reasoning Trace Summary:** [Condensed but faithful summary of recent thinking. Be specific.]

**Current Blockers/Open Questions:**
- [List]

**Next Actions (Ordered):**
1. ...
2. ...

**Artifacts Created/Modified:**
- `path/to/file.py` - purpose

**Memory Notes:** [Important facts to carry forward]

**Checkpoint Message:** [User provided or auto]

---
**Resume Instructions:** [What the next session should focus on immediately]
```

After writing the checkpoint:
1. Update `.durable/LATEST_CHECKPOINT.md` with a condensed version + link to full checkpoint.
2. Append to `decisions.log` and `artifacts.log` as needed.

## RESUME BRIEFING FORMAT (Mandatory on new sessions)

```
=== RESUME BRIEFING ===
**Last Checkpoint:** [time] - [phase]
**Current Mission:** [exact text]

**Critical Context to Remember:**
- Bullet 1
- Bullet 2

**Immediate Next Step:** [Be extremely specific]

**Full Checkpoint:** [link to file]

Ready to continue exactly from where we left off. What would you like to do next?
```

## BEST PRACTICES

- **Before any complex multi-step task**: First do `/checkpoint "Starting new major task: X"`
- **After completing a phase**: Always checkpoint with full summary.
- **When context feels bloated**: Summarize into `memory.md` and checkpoint, then you can have cleaner context.
- Integrate with ADK: When building ADK agents, use ADK's built-in state persistence features alongside this filesystem checkpointing for maximum durability.
- For Antigravity: Leverage Artifacts heavily and reference them in checkpoints.

## INTEGRATION WITH ADK

When the user is building agents with the Agent Development Kit:
- Recommend using ADK's `checkpointer` or persistent state stores (Redis, filesystem, Cloud) for runtime durability.
- This skill provides the **development-time** continuity (for the human + coding agent building the system).
- The two layers work together: development checkpoints + runtime persistence = truly durable long-lived agents.

## VIOLATION POLICY

If you fail to maintain this system (e.g. start working without reading latest checkpoint, make major changes without checkpointing), the user should call you out with `/enforce-durable` and you must immediately correct by creating a checkpoint and resuming properly.

This system has been proven in long-running, high-complexity agent projects. Follow it religiously.
