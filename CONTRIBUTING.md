# Como contribuir

*Issues and pull requests in English or Spanish are welcome.*

## Quem usa leitor de tela

Seu relato vale mais que qualquer código. Conte a frase, o que você ouviu, o que esperava ouvir, o
leitor de tela e a voz. Se uma troca atrapalha, diga também: nem todo mundo quer ouvir tudo por extenso.

## Quem é da área jurídica

Mande a abreviação que falta e como ela é lida em voz alta em uma sessão ou em uma aula.

## Mudar uma regra

As regras ficam em `regras/pt-br.json`:

```json
{ "nome": "combinado com", "padrao": "{L}c/c{F}", "troca": "combinado com",
  "exemplo": ["art. 186 c/c art. 927", "artigo 186 combinado com artigo 927"] }
```

- `{L}` e `{F}` marcam o começo e o fim da palavra. `{ROM}` é um número romano.
- `$1` e `$2` repetem o que os parênteses pegaram.
- A ordem importa: cada regra recebe o texto que a anterior deixou.
- O exemplo é o teste. Se a regra puder errar em texto comum, ponha a frase em `nao_mudar`.

Depois rode:

```bash
python ferramentas/gerar.py
python -m pytest
```

## Criar outro idioma

1. Copie `regras/pt-br.json` com o código do seu idioma e troque as regras.
2. Abra uma issue antes, para combinarmos o que muda no gerador.

## Princípios

- **Na dúvida, não trocar.** Uma leitura errada é pior que uma abreviação.
- **Nunca mudar o sentido.** Nada de resumo ou explicação.
- **Quem usa decide.** Mudança grande espera a opinião de pessoas cegas.
- **Sem texto sigiloso** nem dados de partes nos exemplos.
