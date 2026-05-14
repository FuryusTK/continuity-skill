#!/usr/bin/env python3
"""
Durable Checkpoint Tool for ADK & Antigravity Agents
Windows-compatible CLI for managing checkpoints and continuity.
"""

import sys
import json
import argparse
from datetime import datetime
from pathlib import Path
from typing import Optional

DURABLE_DIR = Path(".durable")
CHECKPOINTS_DIR = DURABLE_DIR / "checkpoints"
LATEST_FILE = DURABLE_DIR / "LATEST_CHECKPOINT.md"


def ensure_structure():
    DURABLE_DIR.mkdir(exist_ok=True)
    CHECKPOINTS_DIR.mkdir(exist_ok=True)
    
    templates = {
        "memory.md": "# Project Memory\n\nPermanent knowledge and context.\n",
        "lessons.md": "# Lessons Learned\n\nMeta-cognitive learnings from this project.\n",
        "decisions.log": "# Critical Decisions Log\n\n",
        "artifacts.log": "# Artifacts Log\n\nList of all important files and their purpose.\n",
        "current-phase.txt": "initialization",
    }
    for name, content in templates.items():
        path = DURABLE_DIR / name
        if not path.exists():
            path.write_text(content)
    
    config_path = DURABLE_DIR / "config.json"
    if not config_path.exists():
        config = {
            "autosave": "remind",
            "current_mission": "Not yet defined",
            "last_checkpoint": None,
        }
        config_path.write_text(json.dumps(config, indent=2))


def init_system():
    ensure_structure()
    print(" Durable Checkpoint System initialized")
    print(f"  Directory: {DURABLE_DIR.resolve()}")
    print()
    print("  Files created:")
    for f in sorted(DURABLE_DIR.iterdir()):
        if f.is_file():
            print(f"    {f.name}")
    print()
    print("  Commands:")
    print("    python tools/durable_checkpoint.py checkpoint <message>")
    print("    python tools/durable_checkpoint.py resume")
    print("    python tools/durable_checkpoint.py lesson <title> <content>")
    print("    python tools/durable_checkpoint.py decision <title> <content>")
    print("    python tools/durable_checkpoint.py artifact <filepath> <purpose>")
    print("    python tools/durable_checkpoint.py status")


def create_checkpoint(message: str = "Manual checkpoint", phase: Optional[str] = None):
    ensure_structure()
    
    timestamp_raw = datetime.now()
    timestamp_file = timestamp_raw.strftime("%Y-%m-%d_%H%M%S")
    timestamp_display = timestamp_raw.strftime("%Y-%m-%d %H:%M:%S")
    checkpoint_path = CHECKPOINTS_DIR / f"checkpoint_{timestamp_file}.md"
    
    mission = "Unknown mission"
    current_phase = phase
    try:
        config = json.loads((DURABLE_DIR / "config.json").read_text())
        mission = config.get("current_mission", mission)
        if not current_phase:
            current_phase = config.get("current_phase", None)
    except:
        pass
    
    if not current_phase:
        try:
            current_phase = (DURABLE_DIR / "current-phase.txt").read_text().strip()
        except:
            current_phase = "In Progress"
    
    artifacts = ""
    try:
        if (DURABLE_DIR / "artifacts.log").exists():
            lines = (DURABLE_DIR / "artifacts.log").read_text().strip().split("\n")
            artifact_lines = [l for l in lines if l.startswith("-")]
            if artifact_lines:
                artifacts = "\n".join(artifact_lines[:5])
    except:
        pass
    
    decisions = ""
    try:
        if (DURABLE_DIR / "decisions.log").exists():
            lines = (DURABLE_DIR / "decisions.log").read_text().strip().split("\n")
            decision_lines = [l for l in lines if l.startswith("-")]
            if decision_lines:
                decisions = "\n".join(decision_lines[-3:])
    except:
        pass
    
    memory_notes = ""
    try:
        mem = (DURABLE_DIR / "memory.md").read_text().strip()
        if len(mem) > 100:
            memory_notes = mem.split("\n", 2)[-1][:500]
    except:
        pass
    
    content = f"""# Checkpoint - {timestamp_display}

**Mission:** {mission}
**Phase:** {current_phase or 'In Progress'}
**Progress:**
- Checkpoint created at {timestamp_file}

**Key Decisions Made:**
{decisions or '- (Log decisions with /continue decision)'}

**Reasoning Trace Summary:**
{message}

**Current Blockers/Open Questions:**
- (Review latest work)

**Next Actions (Ordered):**
1. Continue with current plan

**Artifacts Created/Modified:**
{artifacts or '- (Track artifacts with /continue artifact)'}

**Memory Notes:**
{memory_notes or '- (Update memory.md with key facts)'}

---
**Resume Instructions:** Read this file, then memory.md, lessons.md, and artifacts.log. Continue from current phase.
"""

    checkpoint_path.write_text(content, encoding="utf-8")
    print(f" Checkpoint created: {checkpoint_path}")
    
    latest_content = f"""# LATEST CHECKPOINT (created {timestamp_display})

**Full Checkpoint:** `{checkpoint_path}`

**Summary:** {message}

**Phase:** {current_phase or 'In Progress'}

**Last Updated:** {timestamp_raw.isoformat()}

---
*This file is automatically maintained by the durable checkpoint system.*
"""
    LATEST_FILE.write_text(latest_content, encoding="utf-8")
    
    try:
        config = json.loads((DURABLE_DIR / "config.json").read_text())
        config["last_checkpoint"] = str(checkpoint_path)
        if current_phase:
            config["current_phase"] = current_phase
        (DURABLE_DIR / "config.json").write_text(json.dumps(config, indent=2))
        if current_phase:
            (DURABLE_DIR / "current-phase.txt").write_text(current_phase)
    except:
        pass
    
    print(f" Updated: LATEST_CHECKPOINT.md, config.json")
    return checkpoint_path


def resume_briefing():
    ensure_structure()
    
    if LATEST_FILE.exists():
        print("=" * 60)
        print("  RESUME BRIEFING")
        print("=" * 60)
        print()
        print(LATEST_FILE.read_text())
        print()
        print("  Also review:")
        print(f"    .durable/memory.md")
        print(f"    .durable/lessons.md")
        print(f"    .durable/artifacts.log")
        print(f"    .durable/decisions.log")
        print()
        print(" Ready to continue with full context preserved.")
    else:
        print(" No checkpoint found. Run: python tools/durable_checkpoint.py init")


def log_lesson(title: str, content: str):
    ensure_structure()
    lesson_file = DURABLE_DIR / "lessons.md"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    with open(lesson_file, "a", encoding="utf-8") as f:
        f.write(f"\n## {title} ({timestamp})\n\n{content}\n\n---\n")
    print(f" Lesson logged: {title}")


def log_decision(title: str, content: str):
    ensure_structure()
    decision_file = DURABLE_DIR / "decisions.log"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    with open(decision_file, "a", encoding="utf-8") as f:
        f.write(f"- **{title}** ({timestamp}): {content}\n")
    print(f" Decision logged: {title}")


def log_artifact(filepath: str, purpose: str):
    ensure_structure()
    artifact_file = DURABLE_DIR / "artifacts.log"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    with open(artifact_file, "a", encoding="utf-8") as f:
        f.write(f"- `{filepath}` - {purpose} ({timestamp})\n")
    print(f" Artifact logged: {filepath}")
    
    try:
        config = json.loads((DURABLE_DIR / "config.json").read_text())
        config.setdefault("artifacts", []).append({"path": filepath, "purpose": purpose, "timestamp": timestamp})
        (DURABLE_DIR / "config.json").write_text(json.dumps(config, indent=2))
    except:
        pass


def show_status():
    ensure_structure()
    
    print("=" * 60)
    print("  PROJECT STATUS")
    print("=" * 60)
    print()
    
    if LATEST_FILE.exists():
        print(LATEST_FILE.read_text())
    
    try:
        phase = (DURABLE_DIR / "current-phase.txt").read_text().strip()
        print(f" Current Phase: {phase}")
    except:
        pass
    
    try:
        config = json.loads((DURABLE_DIR / "config.json").read_text())
        print(f" Autosave: {config.get('autosave', 'unknown')}")
        print(f" Mission: {config.get('current_mission', 'Not defined')}")
    except:
        pass
    
    print()
    print(" Recent Artifacts:")
    try:
        lines = (DURABLE_DIR / "artifacts.log").read_text().strip().split("\n")
        artifact_lines = [l for l in lines if l.startswith("-")][-5:]
        for l in artifact_lines:
            print(f"  {l}")
    except:
        print("  (none)")
    
    print()
    print(" Recent Decisions:")
    try:
        lines = (DURABLE_DIR / "decisions.log").read_text().strip().split("\n")
        decision_lines = [l for l in lines if l.startswith("-")][-3:]
        for l in decision_lines:
            print(f"  {l}")
    except:
        print("  (none)")
    
    print()
    total_cps = len(list(CHECKPOINTS_DIR.glob("checkpoint_*.md")))
    print(f" Total checkpoints: {total_cps}")


def main():
    parser = argparse.ArgumentParser(description="Durable Checkpoint CLI")
    subparsers = parser.add_subparsers(dest="command")
    
    cp = subparsers.add_parser("init", help="Initialize durable structure")
    cp = subparsers.add_parser("checkpoint", help="Create a checkpoint")
    cp.add_argument("message", nargs="?", default="Manual checkpoint")
    cp.add_argument("--phase", help="Current phase")
    
    subparsers.add_parser("resume", help="Show resume briefing")
    
    lesson = subparsers.add_parser("lesson", help="Log a lesson")
    lesson.add_argument("title")
    lesson.add_argument("content", nargs="+")
    
    decision = subparsers.add_parser("decision", help="Log a decision")
    decision.add_argument("title")
    decision.add_argument("content", nargs="+")
    
    artifact = subparsers.add_parser("artifact", help="Log an artifact")
    artifact.add_argument("filepath")
    artifact.add_argument("purpose", nargs="+")
    
    subparsers.add_parser("status", help="Show project status")
    
    args = parser.parse_args()
    
    if args.command == "init":
        init_system()
    elif args.command == "checkpoint":
        create_checkpoint(args.message, args.phase)
    elif args.command == "resume":
        resume_briefing()
    elif args.command == "lesson":
        log_lesson(args.title, " ".join(args.content))
    elif args.command == "decision":
        log_decision(args.title, " ".join(args.content))
    elif args.command == "artifact":
        log_artifact(args.filepath, " ".join(args.purpose))
    elif args.command == "status":
        show_status()
    else:
        ensure_structure()
        print("Durable Checkpoint System")
        print("Available commands: init, checkpoint, resume, lesson, decision, artifact, status")
        print()
        print("Usage:")
        print("  python tools/durable_checkpoint.py init")
        print("  python tools/durable_checkpoint.py checkpoint 'message' [--phase 'name']")
        print("  python tools/durable_checkpoint.py resume")
        print("  python tools/durable_checkpoint.py lesson 'title' 'content'")
        print("  python tools/durable_checkpoint.py decision 'title' 'content'")
        print("  python tools/durable_checkpoint.py artifact 'path/file.py' 'purpose'")
        print("  python tools/durable_checkpoint.py status")


if __name__ == "__main__":
    main()
