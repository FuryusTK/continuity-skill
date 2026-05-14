#!/bin/bash
echo "=== ADK Durable Continuity Skill Setup ==="

# Create directories
mkdir -p .durable/checkpoints tools

# Make script executable
chmod +x tools/durable_checkpoint.py

echo "✅ Structure created."
echo ""
echo "To use:"
echo "1. Copy DURABLE_CHECKPOINT_RULES.md into your IDE's rules directory"
echo "   (e.g. .cursor/rules/, .claude/custom-instructions/, or Antigravity equivalent)"
echo "2. Run: python3 tools/durable_checkpoint.py"
echo "3. Tell your agent: 'Use the adk-durable-continuity skill for all long-running work from now on'"
echo ""
echo "The system is now ready for durable, checkpointed agent development in Antigravity, Cursor, or VS Code."
echo ""
echo "You can now run commands like:"
echo "   python3 tools/durable_checkpoint.py checkpoint 'Initial project setup'"
echo "   python3 tools/durable_checkpoint.py resume"
