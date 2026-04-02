#!/usr/bin/env python3
"""
generate_brief.py — Meeting Intel Brief HTML Generator
Stdlib-only. Zero pip installs required.

Usage:
  python3 generate_brief.py --json data.json
  python3 generate_brief.py --json data.json --output brief.html
  python3 generate_brief.py --help

JSON input format (see --schema for full spec):
  {
    "person": {"name": "...", "role": "...", "background": "...", "cares_about": "...", "hook": "..."},
    "company": {"name": "...", "url": "...", "snapshot": ["bullet1", "bullet2", ...]},
    "meeting": {"type": "sales", "date": "2026-04-05", "why_it_matters": "..."},
    "openers": ["opener1", "opener2", "opener3", "opener4", "opener5"],
    "questions": ["q1", "q2", "q3"],
    "watch_out": ["point1", "point2"]
  }
"""

import argparse
import json
import sys
import os
from datetime import datetime
from html import escape


MEETING_TYPE_COLORS = {
    "sales": ("#10b981", "Sales Call"),
    "investor": ("#8b5cf6", "Investor Pitch"),
    "interview": ("#3b82f6", "Job Interview"),
    "partnership": ("#f59e0b", "Partnership"),
    "client": ("#06b6d4", "Client Briefing"),
    "other": ("#6b7280", "Meeting"),
}

MEETING_TYPE_ICONS = {
    "sales": "💼",
    "investor": "📈",
    "interview": "🎯",
    "partnership": "🤝",
    "client": "🏢",
    "other": "📅",
}


def get_meeting_meta(meeting_type: str) -> tuple[str, str, str]:
    key = meeting_type.lower().strip()
    for k, (color, label) in MEETING_TYPE_COLORS.items():
        if k in key:
            return color, label, MEETING_TYPE_ICONS[k]
    return "#6b7280", meeting_type.title(), "📅"


def format_date(date_str: str) -> str:
    try:
        d = datetime.strptime(date_str, "%Y-%m-%d")
        return d.strftime("%B %d, %Y")
    except Exception:
        return date_str


def build_html(data: dict) -> str:
    person = data.get("person", {})
    company = data.get("company", {})
    meeting = data.get("meeting", {})
    openers = data.get("openers", [])
    questions = data.get("questions", [])
    watch_out = data.get("watch_out", [])

    person_name = escape(person.get("name", "Unknown"))
    person_role = escape(person.get("role", ""))
    person_background = escape(person.get("background", ""))
    person_cares_about = escape(person.get("cares_about", ""))
    person_hook = escape(person.get("hook", ""))

    company_name = escape(company.get("name", "Unknown Company"))
    company_url = company.get("url", "")
    company_snapshot = company.get("snapshot", [])
    company_initial = company_name[0].upper() if company_name else "?"

    meeting_type = meeting.get("type", "other")
    meeting_date = format_date(meeting.get("date", datetime.now().strftime("%Y-%m-%d")))
    why_it_matters = escape(meeting.get("why_it_matters", ""))

    type_color, type_label, type_icon = get_meeting_meta(meeting_type)

    def li_items(items: list, icon: str = "→", cls: str = "") -> str:
        if not items:
            return '<li class="empty">No data available</li>'
        return "\n".join(
            f'<li class="{cls}"><span class="icon">{icon}</span> {escape(str(item))}</li>'
            for item in items
        )

    snapshot_html = li_items(company_snapshot, "▸", "snapshot-item")
    openers_html = "\n".join(
        f'''<div class="opener-card">
          <div class="opener-num">{i + 1}</div>
          <div class="opener-text">{escape(str(o))}</div>
        </div>'''
        for i, o in enumerate(openers[:5])
    )
    questions_html = li_items(questions[:3], "?", "question-item")
    watch_out_html = li_items(watch_out[:3], "⚠", "watch-item")

    company_link = (
        f'<a href="{escape(company_url)}" target="_blank" rel="noopener">{company_name}</a>'
        if company_url else company_name
    )

    person_intel_rows = []
    if person_background:
        person_intel_rows.append(f'<div class="intel-row"><span class="intel-label">Background</span><span class="intel-val">{person_background}</span></div>')
    if person_cares_about:
        person_intel_rows.append(f'<div class="intel-row"><span class="intel-label">Cares about</span><span class="intel-val">{person_cares_about}</span></div>')
    if person_hook:
        person_intel_rows.append(f'<div class="intel-row hook-row"><span class="intel-label">Your hook</span><span class="intel-val">{person_hook}</span></div>')
    person_intel_html = "\n".join(person_intel_rows) if person_intel_rows else '<div class="intel-row"><span class="intel-val empty">Research not available</span></div>'

    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Brief: {person_name} @ {company_name} — {meeting_date}</title>
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}

    :root {{
      --bg: #0f1117;
      --surface: #161b22;
      --surface-2: #1c2333;
      --border: #30363d;
      --text: #e6edf3;
      --text-muted: #7d8590;
      --text-dim: #484f58;
      --accent: {type_color};
      --accent-dim: {type_color}22;
      --green: #3fb950;
      --yellow: #d29922;
      --red: #f85149;
      --radius: 10px;
      --radius-sm: 6px;
    }}

    body {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif;
      background: var(--bg);
      color: var(--text);
      min-height: 100vh;
      line-height: 1.6;
      padding: 0 0 60px;
    }}

    /* ── HEADER ── */
    .header {{
      background: linear-gradient(135deg, #0d1117 0%, {type_color}18 100%);
      border-bottom: 1px solid var(--border);
      padding: 36px 40px 30px;
      position: relative;
      overflow: hidden;
    }}
    .header::before {{
      content: "";
      position: absolute; inset: 0;
      background: radial-gradient(ellipse at 80% 50%, {type_color}12 0%, transparent 60%);
      pointer-events: none;
    }}
    .header-inner {{ max-width: 860px; margin: 0 auto; position: relative; }}
    .header-top {{ display: flex; align-items: flex-start; gap: 20px; }}
    .avatar {{
      width: 64px; height: 64px; border-radius: 50%;
      background: linear-gradient(135deg, {type_color}44, {type_color}88);
      border: 2px solid {type_color}66;
      display: flex; align-items: center; justify-content: center;
      font-size: 26px; font-weight: 700; color: var(--text); flex-shrink: 0;
    }}
    .header-names {{ flex: 1; }}
    .person-name {{ font-size: 24px; font-weight: 700; letter-spacing: -0.3px; }}
    .person-role {{ color: var(--text-muted); font-size: 14px; margin-top: 2px; }}
    .header-meta {{ display: flex; align-items: center; gap: 12px; margin-top: 12px; flex-wrap: wrap; }}
    .badge {{
      display: inline-flex; align-items: center; gap: 6px;
      padding: 4px 12px; border-radius: 20px; font-size: 12px; font-weight: 600;
      background: {type_color}22; border: 1px solid {type_color}55; color: {type_color};
    }}
    .company-chip {{
      display: inline-flex; align-items: center; gap: 6px;
      padding: 4px 12px; border-radius: 20px; font-size: 12px;
      background: var(--surface-2); border: 1px solid var(--border); color: var(--text-muted);
    }}
    .company-chip a {{ color: var(--text); text-decoration: none; }}
    .company-chip a:hover {{ color: {type_color}; }}
    .date-chip {{ font-size: 12px; color: var(--text-dim); }}

    /* ── LAYOUT ── */
    .main {{ max-width: 860px; margin: 0 auto; padding: 0 40px; }}

    /* ── SECTION ── */
    .section {{
      margin-top: 28px;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      overflow: hidden;
    }}
    .section-header {{
      padding: 14px 20px;
      border-bottom: 1px solid var(--border);
      display: flex; align-items: center; gap: 10px;
      background: var(--surface-2);
    }}
    .section-icon {{ font-size: 16px; }}
    .section-title {{ font-size: 13px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.6px; color: var(--text-muted); }}
    .section-body {{ padding: 20px; }}

    /* ── SNAPSHOT LIST ── */
    ul.snapshot-list, ul.questions-list, ul.watch-list {{
      list-style: none; display: flex; flex-direction: column; gap: 10px;
    }}
    ul li {{ display: flex; align-items: flex-start; gap: 10px; font-size: 14px; line-height: 1.6; }}
    ul li .icon {{ flex-shrink: 0; margin-top: 2px; }}
    .snapshot-item .icon {{ color: var(--accent); }}
    .question-item .icon {{ color: var(--green); font-weight: 700; font-family: monospace; }}
    .watch-item .icon {{ color: var(--yellow); }}
    li.empty {{ color: var(--text-dim); font-style: italic; }}

    /* ── PERSON INTEL ── */
    .intel-grid {{ display: flex; flex-direction: column; gap: 14px; }}
    .intel-row {{ display: flex; gap: 16px; align-items: flex-start; }}
    .intel-label {{
      font-size: 11px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px;
      color: var(--text-dim); min-width: 100px; padding-top: 2px; flex-shrink: 0;
    }}
    .intel-val {{ font-size: 14px; color: var(--text); line-height: 1.6; }}
    .intel-val.empty {{ color: var(--text-dim); font-style: italic; }}
    .hook-row .intel-label {{ color: {type_color}; }}
    .hook-row .intel-val {{
      color: var(--text);
      background: {type_color}11;
      border: 1px solid {type_color}33;
      padding: 8px 12px;
      border-radius: var(--radius-sm);
    }}

    /* ── WHY IT MATTERS ── */
    .why-text {{
      font-size: 15px; line-height: 1.8; color: var(--text);
      padding: 4px 0;
      border-left: 3px solid {type_color};
      padding-left: 16px;
    }}

    /* ── OPENERS ── */
    .openers-grid {{ display: flex; flex-direction: column; gap: 12px; }}
    .opener-card {{
      display: flex; gap: 14px; align-items: flex-start;
      background: var(--surface-2); border: 1px solid var(--border);
      border-radius: var(--radius-sm); padding: 14px 16px;
      transition: border-color 0.15s;
    }}
    .opener-card:hover {{ border-color: {type_color}66; }}
    .opener-num {{
      width: 26px; height: 26px; border-radius: 50%; flex-shrink: 0;
      background: {type_color}22; border: 1px solid {type_color}44;
      color: {type_color}; font-size: 12px; font-weight: 700;
      display: flex; align-items: center; justify-content: center;
    }}
    .opener-text {{ font-size: 14px; line-height: 1.6; color: var(--text); }}

    /* ── FOOTER ── */
    .footer {{
      max-width: 860px; margin: 40px auto 0; padding: 0 40px;
      border-top: 1px solid var(--border); padding-top: 20px;
      display: flex; justify-content: space-between; align-items: center;
      font-size: 12px; color: var(--text-dim);
    }}
    .footer a {{ color: var(--text-dim); text-decoration: none; }}
    .footer a:hover {{ color: var(--text-muted); }}

    /* ── PRINT ── */
    @media print {{
      body {{ background: #fff; color: #111; }}
      .header {{ background: #f8f9fa; border-bottom: 2px solid #dee2e6; }}
      .section {{ background: #fff; border: 1px solid #dee2e6; }}
      .section-header {{ background: #f8f9fa; }}
      .opener-card {{ background: #f8f9fa; }}
      :root {{
        --bg: #fff; --surface: #fff; --surface-2: #f8f9fa;
        --border: #dee2e6; --text: #111; --text-muted: #555; --text-dim: #888;
      }}
    }}
  </style>
</head>
<body>

<div class="header">
  <div class="header-inner">
    <div class="header-top">
      <div class="avatar">{company_initial}</div>
      <div class="header-names">
        <div class="person-name">{person_name}</div>
        {f'<div class="person-role">{person_role}</div>' if person_role else ''}
        <div class="header-meta">
          <span class="badge">{type_icon} {type_label}</span>
          <span class="company-chip">🏢 {company_link}</span>
          <span class="date-chip">📅 {meeting_date}</span>
        </div>
      </div>
    </div>
  </div>
</div>

<div class="main">

  <!-- Company Snapshot -->
  <div class="section">
    <div class="section-header">
      <span class="section-icon">🏢</span>
      <span class="section-title">Company Snapshot</span>
    </div>
    <div class="section-body">
      <ul class="snapshot-list">{snapshot_html}</ul>
    </div>
  </div>

  <!-- Person Intel -->
  <div class="section">
    <div class="section-header">
      <span class="section-icon">👤</span>
      <span class="section-title">Person Intel</span>
    </div>
    <div class="section-body">
      <div class="intel-grid">{person_intel_html}</div>
    </div>
  </div>

  <!-- Why This Meeting Matters -->
  {f'''<div class="section">
    <div class="section-header">
      <span class="section-icon">🎯</span>
      <span class="section-title">Why This Meeting Matters</span>
    </div>
    <div class="section-body">
      <div class="why-text">{why_it_matters}</div>
    </div>
  </div>''' if why_it_matters else ''}

  <!-- Conversation Openers -->
  {f'''<div class="section">
    <div class="section-header">
      <span class="section-icon">💬</span>
      <span class="section-title">Conversation Openers</span>
    </div>
    <div class="section-body">
      <div class="openers-grid">{openers_html}</div>
    </div>
  </div>''' if openers else ''}

  <!-- Questions to Ask -->
  {f'''<div class="section">
    <div class="section-header">
      <span class="section-icon">❓</span>
      <span class="section-title">Questions to Ask</span>
    </div>
    <div class="section-body">
      <ul class="questions-list">{questions_html}</ul>
    </div>
  </div>''' if questions else ''}

  <!-- Watch Out For -->
  {f'''<div class="section">
    <div class="section-header">
      <span class="section-icon">⚠️</span>
      <span class="section-title">Watch Out For</span>
    </div>
    <div class="section-body">
      <ul class="watch-list">{watch_out_html}</ul>
    </div>
  </div>''' if watch_out else ''}

</div>

<div class="footer">
  <span>Generated {generated_at} · <a href="https://github.com/FuzulsFriend/meeting-intel-brief" target="_blank">meeting-intel-brief</a></span>
  <span>🖨 <a href="javascript:window.print()">Print / Save PDF</a></span>
</div>

</body>
</html>"""


def main():
    parser = argparse.ArgumentParser(
        description="Generate a Meeting Intel Brief HTML from structured JSON data.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 generate_brief.py --json data.json
  python3 generate_brief.py --json data.json --output my-brief.html
  python3 generate_brief.py --schema   # Print the expected JSON schema

JSON schema:
  {
    "person": {
      "name": "Sarah Chen",
      "role": "VP of Sales",
      "background": "10 years in B2B SaaS, ex-Salesforce, recently promoted",
      "cares_about": "Reducing sales cycle length, team enablement tools",
      "hook": "Both attended SaaStr 2025 — she spoke on enterprise pipeline"
    },
    "company": {
      "name": "Acme Corp",
      "url": "https://acme.com",
      "snapshot": [
        "B2B SaaS platform for enterprise procurement — 200+ customers",
        "Series B ($45M) raised Jan 2026, now 180 employees",
        "Just launched AI-powered vendor matching (Feb 2026)",
        "Customers include Shopify, Zendesk, and Linear"
      ]
    },
    "meeting": {
      "type": "sales",
      "date": "2026-04-05",
      "why_it_matters": "They just raised and are scaling the sales team — prime timing for our tool. She owns the budget and is actively evaluating vendors this quarter."
    },
    "openers": [
      "I saw your team just launched the AI vendor matching — how's adoption been in the first few weeks?",
      "Your Series B announcement mentioned a focus on mid-market expansion — is that where this quarter's hiring is concentrated?",
      "I came across your talk at SaaStr on enterprise pipeline velocity — the point about multi-threading resonated with our customers",
      "I noticed you've been hiring SDRs in EMEA — are you expanding the outbound motion there?",
      "Your engineering blog post about the new matching algorithm was detailed — who was the tech lead on that build?"
    ],
    "questions": [
      "What does your current sales enablement stack look like, and where are the biggest gaps?",
      "When you think about the next 6 months, what's the one workflow that still feels most broken?",
      "Who else is involved in evaluating new tooling — is this a joint decision with RevOps?"
    ],
    "watch_out": [
      "They may already be piloting a competitor — ask early rather than at the end",
      "She recently went through a reorg — be sensitive to team dynamics and don't assume her team structure is stable"
    ]
  }
""",
    )
    parser.add_argument("--json", "-j", metavar="FILE", help="Path to JSON data file")
    parser.add_argument(
        "--output", "-o", metavar="FILE", default=None, help="Output HTML path (default: meeting-brief-[name]-[date].html)"
    )
    parser.add_argument("--schema", action="store_true", help="Print expected JSON schema and exit")
    args = parser.parse_args()

    if args.schema:
        print(__doc__)
        sys.exit(0)

    if not args.json:
        parser.print_help()
        sys.exit(1)

    json_path = args.json
    if not os.path.exists(json_path):
        print(f"Error: File not found: {json_path}", file=sys.stderr)
        sys.exit(1)

    with open(json_path, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as e:
            print(f"Error: Invalid JSON — {e}", file=sys.stderr)
            sys.exit(1)

    html = build_html(data)

    if args.output:
        out_path = args.output
    else:
        name_slug = data.get("person", {}).get("name", "brief").lower().replace(" ", "-")
        date_slug = data.get("meeting", {}).get("date", datetime.now().strftime("%Y-%m-%d"))
        out_path = f"meeting-brief-{name_slug}-{date_slug}.html"

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"✓ Brief generated: {out_path}")
    print(f"  Open with: start {out_path}  (Windows) | open {out_path}  (Mac)")


if __name__ == "__main__":
    main()
