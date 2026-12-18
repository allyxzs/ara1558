"""Core: cooperative assembly quorum, votes and agenda planning."""
import json, math
EXAMPLE = json.loads('{"members_total": 120, "present": 84, "quorum_percent": 50, "votes_for": 61, "votes_against": 15, "abstentions": 8, "approval_percent": 50, "agenda": [{"title": "Accounts approval", "minutes": 30, "owner": "Treasurer"}, {"title": "New collection point", "minutes": 25, "owner": "Operations"}, {"title": "Surplus distribution", "minutes": 20, "owner": "Board"}, {"title": "Election of council", "minutes": 35, "owner": "Secretary"}]}')
def _clamp(x):
    return max(0, min(100, round(x)))
def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    total = data.get("members_total"); present = data.get("present")
    if not isinstance(total, (int, float)) or total <= 0:
        raise ValueError("members_total must be positive")
    if not isinstance(present, (int, float)) or present < 0 or present > total:
        raise ValueError("present must be between 0 and members_total")
    quorum_pct = data.get("quorum_percent", 50)
    approval_pct_needed = data.get("approval_percent", 50)
    if not (0 < quorum_pct <= 100) or not (0 < approval_pct_needed <= 100):
        raise ValueError("quorum_percent/approval_percent must be 1..100")
    vf = data.get("votes_for", 0); va = data.get("votes_against", 0); ab = data.get("abstentions", 0)
    if min(vf, va, ab) < 0:
        raise ValueError("votes cannot be negative")
    agenda = data.get("agenda") or []
    quorum_needed = math.ceil(total * quorum_pct / 100)
    quorum_met = present >= quorum_needed
    votes_cast = vf + va + ab
    decided = vf + va
    approval = (vf / decided * 100) if decided else 0.0
    approved = quorum_met and decided > 0 and approval >= approval_pct_needed
    warnings = []
    if not quorum_met:
        warnings.append(f"quorum not met: {present:.0f} present, {quorum_needed} needed")
    if votes_cast > present:
        warnings.append(f"votes cast ({votes_cast:.0f}) exceed members present ({present:.0f})")
    if decided == 0:
        warnings.append("no votes for or against yet")
    rows = []
    agenda_minutes = 0
    max_min = max([a.get("minutes", 0) for a in agenda], default=1) or 1
    for a in agenda:
        minutes = a.get("minutes", 0)
        if minutes <= 0:
            raise ValueError("agenda minutes must be positive")
        agenda_minutes += minutes
        rows.append({"title": a.get("title", "item"),
                      "detail": f"{minutes:.0f} min · {a.get('owner', '')}",
                      "status": "warn" if minutes > 45 else "ok",
                      "bar": minutes / max_min * 100})
    if not rows:
        rows = [{"title": "Votes for", "detail": f"{vf:.0f}", "status": "ok", "bar": approval},
                {"title": "Votes against", "detail": f"{va:.0f}", "status": "warn", "bar": 100 - approval}]
    attendance = present / total * 100
    score = _clamp(attendance * 0.5 + (50 if quorum_met else 0) - (15 if votes_cast > present else 0))
    headline = "approved" if approved else ("quorum ok" if quorum_met else "no quorum")
    return {"score": score, "headline": headline,
             "kpi_values": [f"{present:.0f}/{total:.0f}", str(quorum_needed),
                            f"{approval:.1f}", f"{agenda_minutes:.0f}"],
             "rows": rows, "warnings": warnings,
             "quorum_met": quorum_met, "approved": approved}
def demo():
    return analyze(EXAMPLE)
def chart_svg(summary):
    def xml(s):
        return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    rows = summary["rows"]; h = 90 + len(rows) * 44
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{h}" viewBox="0 0 900 {h}">',
           f'<rect width="900" height="{h}" fill="#0a0e14"/>',
           '<text x="36" y="48" font-family="sans-serif" font-size="26" font-weight="bold" fill="#f2f6fa">ARA 1558 — Cooperative Governance Planner</text>']
    for i, r in enumerate(rows):
        y = 84 + i * 44; w = max(0, min(100, r["bar"])) * 3.8
        out.append(f'<text x="36" y="{y+18}" font-family="sans-serif" font-size="16" fill="#dbe7f0">{xml(str(r["title"])[:30])}</text>')
        out.append(f'<rect x="330" y="{y}" width="380" height="20" rx="10" fill="#ffffff22"/>')
        out.append(f'<rect x="330" y="{y}" width="{w:.0f}" height="20" rx="10" fill="#a3e635"/>')
        out.append(f'<text x="725" y="{y+18}" font-family="sans-serif" font-size="15" fill="#a8b6c4">{xml(str(r["detail"])[:24])}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
