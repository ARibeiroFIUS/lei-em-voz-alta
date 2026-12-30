"""Gera a extensão do NVDA e as regras da página a partir de `regras/`.

Uso: python ferramentas/gerar.py
"""

from __future__ import annotations

import json
import zipfile

from regras import RAIZ, carregar, expandir, troca_python

VERSAO = "0.1.0"
MANIFESTO = f"""name = leituraJuridica
summary = "Leitura jurídica: leis e decisões em português, lidas como se deve"
description = \"\"\"Troca abreviações jurídicas pela leitura por extenso. Exemplo: "art. 5º, § 1º" vira "artigo quinto, parágrafo primeiro". Não acessa a internet.\"\"\"
author = "André Carvalho Ribeiro"
url = https://github.com/ARibeiroFIUS/lei-em-voz-alta
version = {VERSAO}
docFileName = readme.html
minimumNVDAVersion = 2026.2
lastTestedNVDAVersion = 2026.3
[speechDictionaries]
	[[juridico-pt-br]]
		displayName = Leitura jurídica em português do Brasil
		mandatory = false
"""
AJUDA = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>Leitura jurídica</title></head><body>
<h1>Leitura jurídica</h1>
<p>Depois de instalar, abra as opções de fala do NVDA e marque
"Leitura jurídica em português do Brasil" na lista de dicionários de fala.</p>
<p>Para desligar, desmarque o mesmo item. As regras valem para qualquer texto, em qualquer idioma.</p>
</body></html>
"""


def dicionario(regras: list[tuple[str, str, str]]) -> str:
    """Formato do NVDA: padrão, troca, diferencia maiúsculas (1) e tipo expressão regular (1)."""
    linhas = []
    for nome, padrao, troca in regras:
        campos = [c.replace("#", r"\#") for c in (padrao, troca_python(troca))]
        linhas += [f"#{nome}", "\t".join([*campos, "1", "1"])]
    return "\n".join(linhas) + "\n"


def main() -> None:
    dados = carregar()
    regras = expandir(dados)

    destino = RAIZ / "nvda" / f"leituraJuridica-{VERSAO}.nvda-addon"
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for nome, conteudo in {
            "manifest.ini": MANIFESTO,
            "speechDicts/juridico-pt-br.dic": dicionario(regras),
            "doc/pt_BR/readme.html": AJUDA,
            "doc/en/readme.html": AJUDA,
        }.items():
            # Data fixa: o mesmo conteúdo gera sempre o mesmo arquivo.
            z.writestr(zipfile.ZipInfo(nome, (2026, 12, 30, 0, 0, 0)), conteudo)

    pagina = RAIZ / "web" / "index.html"
    html = pagina.read_text(encoding="utf-8")
    inicio, fim = "/* regras:inicio */", "/* regras:fim */"
    antes, resto = html.split(inicio)
    depois = resto.split(fim)[1]
    js = json.dumps([[p, t] for _, p, t in regras], ensure_ascii=False)
    pagina.write_text(f"{antes}{inicio}{js}{fim}{depois}", encoding="utf-8")
    print(f"{len(regras)} regras: {destino.name} e web/index.html atualizados")


if __name__ == "__main__":
    main()
