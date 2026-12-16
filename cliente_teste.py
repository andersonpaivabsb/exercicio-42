import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVIDOR = Path(__file__).resolve().with_name("servidor_mcp.py")


def extrair_json(resultado):
    estruturado = getattr(resultado, "structuredContent", None)
    if estruturado is not None:
        if isinstance(estruturado, dict) and set(estruturado) == {"result"}:
            return estruturado["result"]
        return estruturado
    for bloco in resultado.content:
        texto = getattr(bloco, "text", None)
        if texto is not None:
            return json.loads(texto)
    raise RuntimeError("Resultado da tool sem conteudo JSON")


async def main() -> dict:
    params = StdioServerParameters(command=sys.executable, args=[str(SERVIDOR)])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            nomes = [t.name for t in tools.tools]

            criar = await session.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
            listar = await session.call_tool("listar_tarefas", {})

            return {
                "tools": nomes,
                "criar_resultado": extrair_json(criar),
                "listar_resultado": extrair_json(listar),
            }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main())))
