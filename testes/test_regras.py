import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "ferramentas"))

from regras import carregar, expandir, ler  # noqa: E402

DADOS = carregar()
EXEMPLOS = [tuple(r["exemplo"]) for r in DADOS["regras"]] + [tuple(e) for e in DADOS["ordinais"]["exemplos"]]
FRASES = json.loads((RAIZ / "testes" / "frases.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize(("entrada", "saida"), EXEMPLOS)
def test_exemplo_de_cada_regra(entrada, saida):
    assert ler(entrada) == saida


@pytest.mark.parametrize("frase", FRASES, ids=lambda f: f["antes"][:40])
def test_frases_completas(frase):
    assert ler(frase["antes"]) == frase["depois"]


@pytest.mark.parametrize("texto", DADOS["nao_mudar"])
def test_nao_mexe_no_que_nao_e_juridico(texto):
    assert ler(texto) == texto


@pytest.mark.parametrize("texto", [e[0] for e in EXEMPLOS] + [f["antes"] for f in FRASES])
def test_ler_duas_vezes_da_no_mesmo(texto):
    assert ler(ler(texto)) == ler(texto)


def test_toda_regra_faz_diferenca():
    for regra in DADOS["regras"]:
        assert regra["exemplo"][0] != regra["exemplo"][1], regra["nome"]


def test_rapido_o_bastante_para_leitor_de_tela():
    linha = FRASES[0]["antes"]
    ler(linha)
    inicio = time.perf_counter()
    for _ in range(100):
        ler(linha)
    assert (time.perf_counter() - inicio) / 100 < 0.01


@pytest.mark.skipif(shutil.which("node") is None, reason="precisa do Node")
def test_navegador_le_igual_ao_python():
    textos = [e[0] for e in EXEMPLOS] + [f["antes"] for f in FRASES] + DADOS["nao_mudar"]
    codigo = (
        "const R=JSON.parse(process.argv[1]).map(([p,t])=>[new RegExp(p,'gu'),t]);"
        "const T=JSON.parse(process.argv[2]);"
        "console.log(JSON.stringify(T.map(x=>R.reduce((s,[p,t])=>s.replace(p,t),x))))"
    )
    regras = json.dumps([[p, t] for _, p, t in expandir(DADOS)])
    r = subprocess.run(["node", "-e", codigo, regras, json.dumps(textos)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert json.loads(r.stdout) == [ler(t) for t in textos]
