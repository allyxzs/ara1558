<p align="center"><img src="assets/demo.gif" alt="ARA 1558 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1558 logo" width="120"></p>

# ARA 1558 — Planificador de Gobernanza Cooperativa

**Quórum, votos y agenda alrededor de una mesa redonda.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1558/actions/workflows/ci.yml/badge.svg)

## Qué hace

Planifica una asamblea cooperativa: quórum necesario y alcanzado, recuento con porcentaje de aprobación, abstenciones, tiempo de agenda y alertas si los votos superan la asistencia.

- Panel oscuro de cristal único: coop circle table, acento #a3e635
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión, gráfico SVG del propio código
- Aviso legal honesto en la interfaz y en los tres README

## Interfaz

![ARA 1558](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1558 demo
./bin/ara1558 assembly exemplo/assembly.json
./bin/ara1558 grafico assets/grafico.svg
./bin/ara1558 serve   # http://127.0.0.1:15580
make check
```

## Demo determinista

```text
ARA 1558 — Cooperative Governance Planner (demo, 2026-12-18)
- Accounts approval            30 min · Treasurer
- New collection point         25 min · Operations
- Surplus distribution         20 min · Board
- Election of council          35 min · Secretary
score 85/100 · approved · 84/120 · 60 · 80.3 · 110
```

## Ejemplo de entrada

[`exemplo/assembly.json`](exemplo/assembly.json) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1558","porta":15580}` |
| GET | `/api/demo` | deterministic demo summary |
| POST | `/api/assembly` | analyze JSON like the example |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Solo ayuda de planificación: esto no es asesoramiento legal y no sustituye a un abogado, contador u organismo oficial cualificado. Las reglas, plazos y formularios varían según el lugar y cambian con el tiempo; confirma en fuentes oficiales antes de actuar.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
