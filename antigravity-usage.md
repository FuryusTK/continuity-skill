# Usando `adk-durable-continuity` no Antigravity

Guia específico para usar esta skill dentro da plataforma Antigravity.

---

## Instalação

### Opção 1 — Clone + Regras (recomendado)

```bash
# No terminal do Antigravity ou no seu ambiente
git clone https://github.com/FuryusTK/continuity-skill.git ~/continuity-skill
```

Depois, no **custom instructions** do Antigravity, adicione:

```
You are operating under the adk-durable-continuity protocol.
Read DURABLE_CHECKPOINT_RULES.md for the full protocol.
Always start sessions with === RESUME BRIEFING ===.
Auto-checkpoint every 10 exchanges, before file writes, and before destructive commands.
```

### Opção 2 — Copiar as regras diretamente

Cole o conteúdo de `DURABLE_CHECKPOINT_RULES.md` nas custom instructions do agente Antigravity.

### Opção 3 — Via opencode skills

Se o Antigravity suportar a pasta de skills do opencode em `~/.config/opencode/skills/`:

```bash
cp -r ~/continuity-skill ~/.config/opencode/skills/adk-durable-continuity
```

---

## Inicializando num projeto novo ou existente

### Projeto sem `.durable/` (primeira vez)

1. Abra o projeto no Antigravity
2. Diga ao agente:

```
Use the adk-durable-continuity skill. Initialize durable memory for this project.
```

3. O agente vai executar `/continue init` e criar a estrutura `.durable/`
4. Pronto — comece a trabalhar. O agente fará auto-checkpoint automaticamente

### Projeto com `.durable/` já existente (retomando)

1. Abra o projeto
2. O agente deve automaticamente rodar `/continue resume` e apresentar o **RESUME BRIEFING**
3. Se não rodar automaticamente, digite:

```
/continue resume
```

---

## Fluxo de Trabalho Típico no Antigravity

### Sessão 1 — Descoberta e Configuração

```
Voce: "Inicializa durabilidade para este projeto"
Agente: /continue init → estrutura criada
Voce: "Estamos construindo um microservico de pagamentos"
Agente: /continue checkpoint "Projeto mapeado: microservico de pagamentos" --phase "Discovery"
        /continue decision "Stack" "FastAPI + PostgreSQL + Redis"
```

### Sessão 1 — Trabalhando

O agente vai fazer auto-checkpoint a cada ~10 trocas. Você também pode fazer manual:

```
Voce: "Implementa o endpoint de criacao de cobranca"
Agente: [escreve código]
        (auto-checkpoint após 10 trocas)
Agente: [mais código]
Voce: "Vou parar por aqui, salva o estado"
Agente: /continue checkpoint "Endpoint de cobranca implementado" --phase "Implementation"
```

### Sessão 2 — Retomando (no dia seguinte)

```
Agente:
=== RESUME BRIEFING ===
**Last Checkpoint:** 2026-05-14 22:30 — Implementation
**Current Mission:** Microserviço de pagamentos

**Critical Context to Remember:**
- FastAPI + PostgreSQL + Redis
- Endpoint de cobrança implementado, falta validação de cartão

**Immediate Next Step:**
Implementar validação de cartão de crédito em `src/payment/validator.py`

Voce: "Continua da validacao de cartao"
```

---

## Comandos Rápidos no Antigravity

| O que escrever para o agente | O que acontece |
|------------------------------|----------------|
| "Inicializa durabilidade" | `/continue init` |
| "Salva estado" | `/continue checkpoint "manual"` |
| "De onde paramos?" | `/continue resume` |
| "Registra decisao: usar Redis" | `/continue decision "Redis" "Cache e fila"` |
| "Criei src/main.py — registra" | `/continue artifact "src/main.py" "Entry point"` |
| "Licao: testar em staging primeiro" | `/continue lesson "Staging" "Sempre testar em staging antes de prod"` |
| "Status do projeto" | `/continue status` |
| "Você está seguindo o protocolo?" | `/enforce-durable` (violation recovery) |

---

## Dicas para Antigravity

1. **Agents longos**: Se o agente ficar lento ou começar a "esquecer", peça: "Faz consolidacao de contexto". Ele vai condensar em `memory.md` e dar checkpoint.

2. **Múltiplos projetos**: Cada projeto tem seu próprio `.durable/`. Não há conflito.

3. **Compartilhar entre PCs**: Inclua `.durable/` no `.gitignore` ou versione — você escolhe. O checkpoint é projetado pra ser versionado (é markdown puro).

4. **Se o agente morrer no meio de uma operação**: Na próxima sessão, o Resume Protocol detecta "sessão interrompida" e o agente pergunta se precisa recovery.

5. **Artifacts do Antigravity**: Quando o agente criar artifacts (diagramas, specs, etc.), registre com `/continue artifact` para não perder o contexto visual também.
