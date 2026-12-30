# Lei em Voz Alta ("The Law, Out Loud")

Open rules that make computers read legal text the way a person would.

*[Leia em português](README.md)*

Blind people study law, practise it, judge cases and are parties to them. Yet a screen reader does not
know how to read a statute. With factory settings in Brazilian Portuguese, the free NVDA screen reader
turns "art. 5º, § 1º" into "art 5 o, 1 o", and the section sign is lost. With these rules, the listener
hears "artigo quinto, parágrafo primeiro".

This was measured by running NVDA source code from December 2026 in a simulation, not on Windows.

- `regras/pt-br.json` holds the rules, each with an example that is also its test.
- `nvda/` holds an NVDA add-on built from the same rules, for NVDA 2026.2 or newer.
- `web/index.html` is a page that speaks the text and shows what changed.
- `ferramentas/regras.py` is the Python reference, with no dependencies.

**Version 0.1 has not yet been tested by blind users or on a real Windows machine.** Those reports are
the most valuable help right now.

Each language is one file. If statutes in your language are read badly, you can add yours:
see [CONTRIBUTING.md](CONTRIBUTING.md). License: [MIT](LICENSE).
