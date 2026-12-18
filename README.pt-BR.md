<p align="center"><img src="assets/demo.gif" alt="ARA 1558 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1558 logo" width="120"></p>

# ARA 1558 — Planejador de Governança Cooperativa

**Quórum, votos e pauta em volta de uma mesa redonda.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1558/actions/workflows/ci.yml/badge.svg)

## O que faz

Planeja uma assembleia de cooperativa: quórum necessário e atingido, apuração com percentual de aprovação, abstenções, tempo de pauta e alertas quando os votos superam os presentes.

- Dashboard escuro de vidro único: coop circle table, acento #a3e635
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline, gráfico SVG do próprio código
- Ressalva jurídica honesta na interface e nos três READMEs

## Interface

![ARA 1558](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1558 demo
./bin/ara1558 assembly exemplo/assembly.json
./bin/ara1558 grafico assets/grafico.svg
./bin/ara1558 serve   # http://127.0.0.1:15580
make check
```

## Demo determinística

```text
ARA 1558 — Cooperative Governance Planner (demo, 2026-12-18)
- Accounts approval            30 min · Treasurer
- New collection point         25 min · Operations
- Surplus distribution         20 min · Board
- Election of council          35 min · Secretary
score 85/100 · approved · 84/120 · 60 · 80.3 · 110
```

## Exemplo de entrada

[`exemplo/assembly.json`](exemplo/assembly.json) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1558","porta":15580}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/assembly` | analyze JSON like the example |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Apenas ajuda de planejamento — isto não é aconselhamento jurídico e não substitui advogado, contador ou órgão oficial qualificado. Regras, prazos e formulários variam por local e mudam com o tempo; confirme em fontes oficiais antes de agir.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
