"""CLI do ARA 158 — Libras Essencial."""
import json
import sys

from . import __version__
from .core import RESSALVA, buscar, demo, grafico_svg, soletrar
from .server import serve

USO = """ARA 158 · Libras Essencial — sinais básicos e cultura surda

Uso:
  ara158 demo                  demonstração determinística offline
  ara158 buscar <termo>        busca sinais e letras
  ara158 soletrar <palavra>    soletra no alfabeto manual
  ara158 estudar <arquivo>     lê JSON {"termos":[...],"palavra":"..."}
  ara158 grafico [arquivo]     gera o grafico.svg (padrão: assets/grafico.svg)
  ara158 serve                 sobe a página em http://127.0.0.1:1580
  ara158 --version
"""


def main(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("-h", "--help", "ajuda"):
        print(USO)
        return 0
    cmd, resto = args[0], args[1:]
    if cmd == "--version":
        print(f"ara158 {__version__}")
    elif cmd == "demo":
        print(json.dumps(demo(), ensure_ascii=False, indent=2))
    elif cmd == "buscar" and resto:
        achados = buscar(" ".join(resto))
        for a in achados:
            print(f"• {a['nome']} ({a['categoria']}): {a['descricao']}")
        if not achados:
            print("Nada encontrado — tente outra palavra.")
        print(f"\n{RESSALVA}")
    elif cmd == "soletrar" and resto:
        for item in soletrar(" ".join(resto)):
            print(f"{item['letra']} — {item['descricao']}")
    elif cmd == "estudar" and resto:
        with open(resto[0], encoding="utf-8") as f:
            dados = json.load(f)
        for termo in dados.get("termos", []):
            nomes = [a["nome"] for a in buscar(termo)]
            print(f"{termo}: {', '.join(nomes) if nomes else 'nada encontrado'}")
        palavra = dados.get("palavra", "")
        if palavra:
            print(f"Soletrando {palavra}: {'-'.join(l['letra'] for l in soletrar(palavra))}")
    elif cmd == "grafico":
        destino = resto[0] if resto else "assets/grafico.svg"
        with open(destino, "w", encoding="utf-8") as f:
            f.write(grafico_svg())
        print(f"gráfico gerado em {destino}")
    elif cmd == "serve":
        serve()
    else:
        print(USO, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
