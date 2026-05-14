# Comandos da Skill `adk-durable-continuity`

## Inicialização

| Comando | Descrição |
|---------|-----------|
| `/continue init` | Inicializa a estrutura `.durable/` no projeto |
| `python tools/durable_checkpoint.py init` | Mesmo que acima, via CLI |

---

## Checkpoint (salvar estado)

| Comando | Descrição |
|---------|-----------|
| `/continue checkpoint "mensagem"` | Cria checkpoint com resumo do que foi feito |
| `/continue checkpoint "mensagem" --phase "nome"` | Checkpoint com fase atual |
| `python tools/durable_checkpoint.py checkpoint "mensagem"` | Via CLI |
| `python tools/durable_checkpoint.py checkpoint "msg" --phase "Fase"` | Via CLI com fase |

**Sempre chamar antes de:** fechar sessão, trocar de contexto, fazer mudança complexa.

---

## Resume (continuar de onde parou)

| Comando | Descrição |
|---------|-----------|
| `/continue resume` | Mostra o briefing completo do último checkpoint |
| `python tools/durable_checkpoint.py resume` | Via CLI |

**Sempre chamar ao iniciar uma nova sessão.** O agente deve ler o briefing antes de qualquer ação.

---

## Registro de Decisões

| Comando | Descrição |
|---------|-----------|
| `/continue decision "titulo" "motivo e contexto"` | Registra decisão importante |
| `python tools/durable_checkpoint.py decision "titulo" "conteudo"` | Via CLI |

**Usar quando:** escolher entre alternativas, definir arquitetura, mudar de direção.

---

## Registro de Artefatos

| Comando | Descrição |
|---------|-----------|
| `/continue artifact "caminho/arquivo.py" "propósito"` | Registra arquivo criado |
| `python tools/durable_checkpoint.py artifact "src/main.py" "purpose"` | Via CLI |

**Usar quando:** criar arquivo novo, modificar arquivo importante.

---

## Registro de Lições

| Comando | Descrição |
|---------|-----------|
| `/continue lesson "titulo" "conteudo da licao"` | Registra aprendizado |
| `python tools/durable_checkpoint.py lesson "titulo" "conteudo"` | Via CLI |

**Usar quando:** descobrir algo inesperado, aprender um padrão, evitar repetir erro.

---

## Status

| Comando | Descrição |
|---------|-----------|
| `/continue status` | Mostra status completo do projeto |
| `python tools/durable_checkpoint.py status` | Via CLI |

---

## Fluxo de Uso Recomendado

### Início de sessão
```
/continue resume
```
O agente lê o briefing e continua de onde parou.

### Durante o trabalho
```
/continue decision "Escolha do ORM" "Optamos por SQLAlchemy pela flexibilidade"
/continue artifact "src/models.py" "Modelos do banco de dados"
/continue lesson "Migration lenta" "Rodar migrations em lote, nao uma por uma"
```

### Antes de pausar ou fechar
```
/continue checkpoint "Implementado CRUD de usuarios com autenticacao JWT" --phase "Auth v2"
```

---

## Exemplo de Sessão Completa

```
# Sessão 1
/continue init
/continue checkpoint "Projeto iniciado" --phase "Setup"
/continue decision "FastAPI vs Flask" "FastAPI pela tipagem e performance"
/continue artifact "src/main.py" "Entry point da aplicacao"
/continue checkpoint "Estrutura inicial criada" --phase "Setup"

# Sessão 2 (dia seguinte)
/continue resume
# agente le: "Estrutura inicial criada, proximo passo: criar models"
/continue checkpoint "Models do banco criados" --phase "Database"
/continue lesson "UUID como PK" "Usar UUID evita exposicao de dados sequenciais"
```
