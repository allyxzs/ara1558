"""CLI: demo | assembly <file.json> | grafico [out.svg] | serve | --version [--lang en|pt|es]"""
import json, sys
from .core import analyze, chart_svg, demo
from .server import serve
TITLES = {"en": "Cooperative Governance Planner", "pt": "Planejador de Governança Cooperativa", "es": "Planificador de Gobernanza Cooperativa"}
def print_summary(s, lang="en"):
    print(f"ARA 1558 — {TITLES.get(lang, TITLES['en'])} (demo, 2026-12-18)")
    for r in s["rows"]:
        print(f"- {r['title']:<28} {r['detail']}")
    print(f"score {s['score']}/100 · {s['headline']} · {' · '.join(s['kpi_values'])}")
    for w in s["warnings"]:
        print(f"⚠ {w}")
def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = "en"
    if "--lang" in args:
        i = args.index("--lang")
        if i + 1 < len(args) and args[i+1] in ("pt", "es"):
            lang = args[i+1]
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"):
            print("ara1558 1.0.0")
        elif cmd == "demo":
            print_summary(demo(), lang)
        elif cmd == "assembly":
            if len(args) < 2:
                print("usage: ara1558 assembly exemplo/assembly.json", file=sys.stderr); return 2
            with open(args[1], encoding="utf-8") as f:
                print_summary(analyze(json.load(f)), lang)
        elif cmd == "grafico":
            out = args[1] if len(args) > 1 else "assets/grafico.svg"
            with open(out, "w", encoding="utf-8", newline="\n") as f:
                f.write(chart_svg(demo()))
            print("wrote", out)
        elif cmd == "serve":
            serve()
        else:
            print("commands: demo | assembly <file.json> | grafico [out.svg] | serve | --version  [--lang en|pt|es]", file=sys.stderr)
            return 2
    except Exception as e:
        print(str(e), file=sys.stderr); return 1
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
