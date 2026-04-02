<div align="center">
  <img src="assets/banner.svg" alt="meeting-intel-brief" width="100%"/>
</div>

<br/>

<div align="center">

**A Claude Code skill that researches any company + person before a meeting and generates a beautiful, actionable HTML intelligence brief — in one command.**

[![Claude Code Skill](https://img.shields.io/badge/Claude%20Code-Skill-10b981?style=flat-square&logo=anthropic&logoColor=white)](https://docs.anthropic.com/en/docs/claude-code/skills)
[![Works with](https://img.shields.io/badge/Also%20works%20with-Codex%20%7C%20Gemini%20CLI-7d8590?style=flat-square)](https://agentskills.io/specification)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)
[![Zero dependencies](https://img.shields.io/badge/Python-Zero%20pip%20installs-yellow?style=flat-square&logo=python&logoColor=white)](scripts/generate_brief.py)

</div>

---

## What it does

You have an important call tomorrow — investor, sales, interview, client, partner. You give Claude a name, company, and meeting type. The skill:

1. **Deploys 3 parallel research agents** — company intel, person intel, context/competitive
2. **Synthesizes everything** into the 7 sections that actually matter before a meeting
3. **Generates a beautiful HTML brief** you open in your browser and reference during the call

> *"Before: 45 minutes of googling, scattered tabs, hoping I remembered everything.*
> *After: one command, 2 minutes, a polished brief I can actually use."*

---

## Output example

The brief includes:

| Section | What's inside |
|---|---|
| **Company Snapshot** | What they do, stage/size, recent milestone |
| **Person Intel** | Career summary, what they care about, your shared hook |
| **Why This Meeting Matters** | What they want, what you want, where alignment is |
| **5 Conversation Openers** | Each tied to something specific and real — never generic |
| **3 Questions to Ask** | Designed to uncover what you actually need to know |
| **Watch Out For** | Sensitivities and friction points to navigate |

The output is a **standalone dark-mode HTML file** — no server, no login, just open it. Print-to-PDF ready.

---

## Quick install

```bash
# Claude Code (global — works in all projects)
git clone https://github.com/FuzulsFriend/meeting-intel-brief.git ~/.claude/skills/meeting-intel-brief

# Codex CLI / Gemini CLI / Kiro (universal path)
git clone https://github.com/FuzulsFriend/meeting-intel-brief.git ~/.agents/skills/meeting-intel-brief
```

To update later:
```bash
cd ~/.claude/skills/meeting-intel-brief && git pull
```

---

## Prerequisites

Install these before using the skill for best results. Each takes 1-2 minutes.

### Required MCP (web research)

| MCP | What it does | Install |
|---|---|---|
| **read-website-fast** | Reads any URL and returns clean markdown — the research engine | [github.com/pskl/read-website-fast](https://github.com/pskl/read-website-fast) |

```bash
# Install read-website-fast MCP in Claude Code
/mcp add read-website-fast
```

### Recommended Skills (invoked automatically)

| Skill | Why | Install |
|---|---|---|
| **superpowers** | Provides `dispatching-parallel-agents` — runs 3 research agents in parallel | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) |
| **parallel-web-search** | Fallback web search when MCP isn't available | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) |

```bash
# Install superpowers (includes dispatching-parallel-agents)
/plugin install superpowers@claude-plugins-official

# Or via marketplace
/plugin marketplace add anthropics/claude-plugins-official
```

---

## Usage

Once installed, just tell Claude about your meeting:

```
Prep me for my call tomorrow with Sarah Chen, VP of Sales at Acme Corp
(acme.com). It's a sales call — I want to pitch our analytics platform.
```

```
Brief me on meeting the CEO of Stripe next week for a partnership discussion
```

```
I have a job interview at Linear on Friday — help me prep
```

Claude will collect any missing details, run the research, and drop a `meeting-brief-[name]-[date].html` file in your working directory.

### Manual HTML generation (optional)

If you want to generate the brief yourself from structured data:

```bash
# Run the script directly (zero pip installs)
python3 ~/.claude/skills/meeting-intel-brief/scripts/generate_brief.py --help

# Generate from a JSON file
python3 ~/.claude/skills/meeting-intel-brief/scripts/generate_brief.py \
  --json my-brief-data.json \
  --output my-brief.html
```

See `scripts/generate_brief.py --schema` for the full JSON format.

---

## Meeting types supported

| Type | What the skill prioritizes |
|---|---|
| 🤝 **Sales call** | Pain signals, tech stack, trigger for why they're talking to you now |
| 📈 **Investor pitch** | Portfolio fit, thesis alignment, recent deal activity |
| 🎯 **Job interview** | Tech stack, culture signals, team composition, interviewer background |
| 🤝 **Partnership / BD** | Current partners, audience overlap, what they're building toward |
| 🏢 **Client briefing** | Recent company news, competitive pressure, stakeholder changes |
| 📅 **Other** | General research + smart defaults |

---

## File structure

```
meeting-intel-brief/
├── SKILL.md                       # The skill definition (loaded by Claude)
├── scripts/
│   └── generate_brief.py          # HTML generator — stdlib only, zero pip
├── references/
│   ├── meeting-types.md           # What to prioritize per meeting type
│   └── research-sources.md        # Where to find intel for different situations
└── assets/
    └── banner.svg                 # This README's header image
```

---

## How it works

```
You: "Prep me for my call with [person] at [company]"
          │
          ▼
┌─────────────────────────────────────────────────────────┐
│  3 parallel research agents (run simultaneously)        │
│                                                         │
│  Agent 1: Company Intel                                 │
│  → Homepage, About, Pricing, recent news, job postings  │
│                                                         │
│  Agent 2: Person Intel                                  │
│  → LinkedIn, articles, talks, podcasts                  │
│                                                         │
│  Agent 3: Context Intel                                 │
│  → Meeting type focus, competitors, connection bridges  │
└─────────────────────────────────────────────────────────┘
          │
          ▼
  Synthesis agent: structured 7-section brief
          │
          ▼
  generate_brief.py → meeting-brief-[name]-[date].html
          │
          ▼
  Opens in browser ✓
```

---

## Why the brief is better than manual googling

Most people prep for meetings by opening 10 browser tabs and hoping they remember what they read. This skill:

- **Focuses research on what matters** for the specific meeting type — a sales call needs different intel than an investor pitch
- **Surfaces the unexpected hook** — the shared background, recent article, or specific milestone that opens a real conversation
- **Builds openers from evidence** — every opener is tied to something specific and real, not "I see you're growing fast"
- **Quality-gates before delivery** — if any opener is generic or any section is empty, it goes back and researches more

---

## Contributing

PRs welcome. Focus areas:
- New meeting type templates in `references/meeting-types.md`
- HTML brief improvements in `scripts/generate_brief.py`
- Better research source guidance in `references/research-sources.md`

---

## License

MIT — do whatever you want with it.

---

<div align="center">

**Built by [Tomer Ezri](https://github.com/FuzulsFriend)**

*If this saved you prep time, star it ⭐ — it helps others find it*

</div>
