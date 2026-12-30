# Lei em Voz Alta

Regras abertas para o computador ler textos jurídicos do jeito que uma pessoa leria.

*[Read in English](README.en.md)*

| O que está escrito | O que o leitor de tela fala hoje | Com estas regras |
|---|---|---|
| art. 5º, § 1º | art 5 o, 1 o | artigo quinto, parágrafo primeiro |
| c/c | c barra c | combinado com |
| Lei nº 8.078/90 | lei no 8.078 barra 90 | Lei número 8.078 de 1990 |
| AgInt no AREsp | as siglas, sem sentido | agravo interno no agravo em recurso especial |

A coluna do meio mostra o texto que o NVDA, leitor de tela gratuito, entrega à voz com a configuração
de fábrica em português. Repare que o sinal **§ some**: quem ouve não sabe que ali há um parágrafo.
O resultado vem de uma simulação com o código do NVDA de dezembro de 2026.

Pessoas cegas estudam, advogam, julgam e são partes em processos. A lei precisa chegar inteira a elas.

## O que tem aqui

- **`regras/pt-br.json`:** as regras, cada uma com um exemplo. É o coração do projeto.
- **`nvda/`:** extensão para o NVDA 2026.2 ou mais novo, feita das mesmas regras.
- **`web/index.html`:** página que lê em voz alta e mostra o que mudou. Abre direto no navegador.
- **`ferramentas/regras.py`:** uso em Python, sem dependências.

## Usar no NVDA

1. Baixe o arquivo da pasta `nvda/` e abra com o NVDA ligado.
2. Nas opções de fala, marque "Leitura jurídica em português do Brasil" nos dicionários de fala.

**A versão 0.1 ainda não foi testada em um Windows real nem por pessoas cegas.** O leitor de
dicionários do próprio NVDA aceitou o arquivo em teste automático. Relatos de uso são a ajuda mais
importante agora.

## Usar em Python, na pasta `ferramentas`

```python
from regras import ler

ler("art. 14, § 3º, II, do CDC")
# "artigo 14, parágrafo terceiro, inciso II, do CDC"
```

## Limites conhecidos

- "Rel. Min." continua abreviado, porque a abreviação não diz se é ministro ou ministra.
- O número do processo é lido dígito por dígito ou como números grandes, conforme a voz.
- Em "incisos XXXV e LV", os números romanos dependem da voz.
- As regras não resumem nem explicam. Só trocam a abreviação pela leitura por extenso.

## Outros idiomas

A estrutura aceita um arquivo por idioma. Espanhol, francês, italiano e alemão têm o mesmo problema
com artigos, parágrafos e siglas. Veja [CONTRIBUTING.md](CONTRIBUTING.md).

## Licença

[MIT](LICENSE). Pode usar em leitor de tela, tribunal, escola, aplicativo ou audiolivro.
