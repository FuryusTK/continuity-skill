# ADK Durable Checkpoint & Continuity Skill

**Skill Name:** `adk-durable-continuity`

Uma skill de **memória durável** para agentes de IA que precisam trabalhar em projetos complexos e multi-sessão. Permite que o agente "durma" e "acorde" exatamente de onde parou, preservando raciocínio, decisões, artefatos e contexto entre sessões.

## The Problem It Solves

When building complex, multi-day agent projects:
- Sessions end (credits, rate limits, context window, time)
- You lose the full reasoning history and current state
- Restarting from scratch is expensive and error-prone

This skill creates **"durable memory"** through systematic checkpointing, allowing agents (and you) to "sleep" and resume **exactly** where they left off.

## Core Philosophy

> "Every important thought, decision, or artifact must be durably written to disk before proceeding."

---

## Installation

### OpenCode (auto-discovery)

A skill é descoberta automaticamente pelo OpenCode quando colocada em um dos diretórios abaixo.

**Global** (disponível em todos os projetos):
```bash
# Já instalado via este repositório
~/.config/opencode/skills/adk-durable-continuity/SKILL.md
```

**Local** (apenas no projeto atual):
```bash
git clone https://github.com/FuryusTK/continuity-skill.git
mkdir -p .opencode/skills/
cp -r continuity-skill .opencode/skills/adk-durable-continuity
```

O OpenCode varre estas pastas automaticamente e carrega a skill quando o contexto do projeto corresponder à descrição:

| Path | Scope |
|------|-------|
| `.opencode/skills/<name>/SKILL.md` | Project |
| `~/.config/opencode/skills/<name>/SKILL.md` | Global |
| `.claude/skills/<name>/SKILL.md` | Claude-compatible |

### Antigravity / Cursor / VS Code

1. Copie o conteúdo de `DURABLE_CHECKPOINT_RULES.md` para as custom instructions do agente
2. Ou coloque o arquivo em `.cursor/rules/`, `.claude/` ou equivalente

### CLI direta (qualquer plataforma)
```bash
python tools/durable_checkpoint.py init
python tools/durable_checkpoint.py checkpoint "Mensagem" --phase "Fase"
python tools/durable_checkpoint.py resume
```

---

## Usage

### OpenCode

Use o trigger `/continue` para interagir com a skill:

| Comando | Descrição |
|---------|-----------|
| `/continue init` | Inicializa `.durable/` no projeto |
| `/continue resume` | Briefing completo do último checkpoint |
| `/continue checkpoint "msg"` | Salva estado atual |
| `/continue status` | Status do projeto |
| `/continue decision "titulo" "motivo"` | Registra decisão |
| `/continue artifact "path" "propósito"` | Registra artefato |
| `/continue lesson "titulo" "conteudo"` | Registra lição |

### Antigravity / Cursor / Claude Code

Os comandos originais também funcionam:

| Comando | Descrição |
|---------|-----------|
| `/checkpoint [message]` | Salva estado completo em `.durable/checkpoints/` |
| `/resume` | Lê o último checkpoint e apresenta briefing |
| `/log-lesson "title" "content"` | Adiciona lição a `.durable/lessons.md` |
| `/log-decision "title"` | Registra decisão crítica |
| `/status` | Status atual do projeto |

### CLI direta (Python)

```bash
python tools/durable_checkpoint.py init
python tools/durable_checkpoint.py checkpoint "message" --phase "name"
python tools/durable_checkpoint.py resume
python tools/durable_checkpoint.py lesson "title" "content"
python tools/durable_checkpoint.py decision "title" "content"
python tools/durable_checkpoint.py artifact "path/file.py" "purpose"
python tools/durable_checkpoint.py status
```

---

## Project Structure

```
.durable/
├── LATEST_CHECKPOINT.md          # Último estado (sempre atualizado)
├── checkpoints/                  # Checkpoints imutáveis com timestamp
├── memory.md                     # Conhecimento permanente do projeto
├── lessons.md                    # Lições aprendidas (meta-cognição)
├── decisions.log                 # Decisões importantes e rationale
├── artifacts.log                 # Arquivos criados e seu propósito
├── current-phase.txt             # Fase atual do projeto
└── config.json                   # Configurações (autosave, missão, etc.)
```

---

## Auto-Trigger Protocol

**O agente faz checkpoint automaticamente** nestas situações (sem o usuário pedir):

| Situação | Ação |
|----------|------|
| Início de sessão | `/continue resume` (obrigatório) |
| Antes de criar/editar arquivo (>10 trocas sem checkpoint) | Auto-checkpoint |
| A cada ~10 interações | Auto-checkpoint |
| Antes de comando destrutivo (`rm -rf`, `git reset --hard`) | Auto-checkpoint |
| Contexto >70% | Condensar em memory.md + checkpoint |
| Fim de sessão | Checkpoint final |

---

This skill is inspired by ADK best practices, LangGraph checkpointers, and successful long-running agent projects.

**Criado para OpenCode, Antigravity, Cursor, Claude Code e qualquer agente que precise de memória durável.**
