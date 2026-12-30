"""Lê as regras e aplica no texto. É a referência: a extensão do NVDA e a página usam as mesmas regras."""

from __future__ import annotations

import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def carregar(idioma: str = "pt-br") -> dict:
    return json.loads((RAIZ / "regras" / f"{idioma}.json").read_text(encoding="utf-8"))


def expandir(dados: dict) -> list[tuple[str, str, str]]:
    """Devolve (nome, padrão, troca) na ordem de aplicação. A troca usa $1, $2..."""

    def abrir(padrao: str) -> str:
        for atalho, valor in dados["atalhos"].items():
            padrao = padrao.replace(atalho, valor)
        return padrao

    lista = [(r["nome"], abrir(r["padrao"]), r["troca"]) for r in dados["regras"]]
    for sigla, nome in dados["estados"].items():
        lista.append((f"estado {sigla}", abrir(rf"(?<=[0-9])/{sigla}{{F}}"), f", {nome}"))
    for numero, masculino in ordinais(dados["ordinais"]):
        feminino = re.sub(r"o\b", "a", masculino)
        lista.append((f"{numero}º", rf"(?<![0-9.,]){numero}\.?º", masculino))
        lista.append((f"{numero}ª", rf"(?<![0-9.,]){numero}\.?ª", feminino))
    return lista


def ordinais(dados: dict) -> list[tuple[int, str]]:
    """De 1 a 49, o bastante para artigos, turmas, varas e regiões."""
    unidades = dados["masculino"]
    saida = [(n, nome) for n, nome in enumerate(unidades, 1)]
    for dezena, nome in dados["dezenas"].items():
        saida.append((int(dezena), nome))
        saida += [(int(dezena) + n, f"{nome} {u}") for n, u in enumerate(unidades, 1)]
    return saida


def troca_python(troca: str) -> str:
    return re.sub(r"\$(\d)", r"\\g<\1>", troca.replace("\\", r"\\"))


def ler(texto: str, idioma: str = "pt-br") -> str:
    """Reescreve o texto do jeito que uma pessoa da área jurídica o leria."""
    for padrao, troca in _compiladas(idioma):
        texto = padrao.sub(troca, texto)
    return texto


_CACHE: dict[str, list[tuple[re.Pattern[str], str]]] = {}


def _compiladas(idioma: str) -> list[tuple[re.Pattern[str], str]]:
    if idioma not in _CACHE:
        regras = expandir(carregar(idioma))
        _CACHE[idioma] = [(re.compile(p), troca_python(t)) for _, p, t in regras]
    return _CACHE[idioma]


if __name__ == "__main__":
    import sys

    print(ler(sys.stdin.read()), end="")
