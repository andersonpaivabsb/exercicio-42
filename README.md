# Exercício 4.2 — MCP server local que consome a sua API (4.1)

**Nome completo:** Anderson Paiva
**Módulo 3 — Construindo interfaces (Aula 6: MCP)**

Camada MCP entre um agente de IA e a API REST de TODO list construída no Exercício 4.1. O MCP server expõe duas tools (`criar_tarefa` e `listar_tarefas`) e as implementa chamando a API em `http://localhost:8000`.

```text
Agente / LLM   ──MCP──▶   servidor_mcp.py   ──HTTP──▶   API 4.1 (localhost:8000)
```

O marcador `.autograde-exercise` contém `4.2`.

## Estrutura do repositório

```text
seu-repo/
├── servidor_mcp.py        # MCP server (tools que chamam a API 4.1)
├── cliente_teste.py       # imprime o envelope JSON que o autograder lê
├── requirements.txt       # mcp, httpx
├── README.md
└── .autograde-exercise    # conteúdo: 4.2
```

## Tools expostas

| Tool | Assinatura | Implementação |
|---|---|---|
| `criar_tarefa` | `criar_tarefa(titulo: str) -> dict` | `POST /tarefas` e devolve a tarefa criada |
| `listar_tarefas` | `listar_tarefas() -> list` | `GET /tarefas` e devolve a lista |

Nenhuma tool devolve valor fixo: `id`, `titulo` e `concluida` sempre vêm da API 4.1.

## Envelope de saída do cliente

`cliente_teste.py` sobe o `servidor_mcp.py` via stdio, lista as tools, chama `criar_tarefa` e `listar_tarefas` e imprime no stdout um único JSON:

```json
{
  "tools": ["criar_tarefa", "listar_tarefas"],
  "criar_resultado": {"id": 1, "titulo": "tarefa via mcp", "concluida": false},
  "listar_resultado": [{"id": 1, "titulo": "tarefa via mcp", "concluida": false}]
}
```

## Como rodar localmente

Terminal A — suba a API do 4.1 (reinicie para o store ficar limpo):

```bash
# no repo do 4.1
uvicorn app.main:app --port 8000
```

Terminal B — no repo do 4.2:

```bash
pip install -r requirements.txt
python cliente_teste.py
```

Deve imprimir o envelope JSON com `tools`, `criar_resultado` e `listar_resultado`.

## Decisões de implementação

- **FastMCP/MCPServer**: o `servidor_mcp.py` usa `MCPServer` (SDK MCP 2.x) com fallback para `FastMCP` (SDK MCP 1.x), mantendo as mesmas tools nos dois casos.
- **Cliente robusto a versões do SDK**: `extrair_json` normaliza `structuredContent`, bloco de texto único e múltiplos blocos de texto (o SDK 2.x serializa retornos `list` como um bloco por item). O envelope final sempre tem `criar_resultado` como objeto e `listar_resultado` como lista.
- **Interprete do servidor**: o cliente sobe o servidor com `sys.executable`, garantindo que o subprocesso use o mesmo Python (com `mcp` e `httpx` instalados) que executa o cliente.
- **Stdout limpo**: o cliente imprime apenas `json.dumps(...)`; logs do `httpx` são silenciados para não poluir a captura do autograder.
- **Fonte do dado**: as tools fazem HTTP real na API 4.1 com `httpx` e `raise_for_status()`, então erros da API aparecem como erro da tool em vez de resposta silenciosa.

## Fluxo de entrega

- Desenvolvimento incremental em commits pequenos na branch `feat/mcp-server-tarefas`.
- Pull Request descritivo: `feat: MCP server com tools criar_tarefa e listar_tarefas`.
- Validação real com a API 4.1 no ar e store limpo: `autograde validar 4.2`.
