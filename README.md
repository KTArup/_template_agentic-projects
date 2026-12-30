# KT-agentic-projects template

An empty, ready-to-use layout for a private **KT-agentic-projects** repo: one folder per engineering
project with its facts, evidence, decisions, project-only scripts, workflows, connection pages and
case studies, read by agents (Claude Code, Copilot) next to the tool repos. This template holds no
project data.

Use it with **Use this template** on GitHub (or copy it) and make the new repo **private**: it is
meant to carry project data, models and outputs between your own machines.

```text
KT-agentic-projects/
├─ AGENTS.md                 # the one rules file (CLAUDE.md and Copilot point to it)
├─ skills/project-context/   # load one project's facts and files
├─ projects/
│  ├─ README.md              # project index: code, aliases, folder
│  └─ _TEMPLATE/             # copy to projects/<CODE>/ for a new project
│     ├─ README.md           # code, aliases, standards, units, key people, file index
│     ├─ hierarchy.md        # steel hierarchy and naming
│     ├─ decisions.yaml      # project decisions
│     ├─ friction.yaml       # open tool blockers for this project
│     ├─ evidence/           # captured extracts and references
│     ├─ scripts/ tests/     # project-only scripts and their tests
│     ├─ workflows/          # project-specific procedures
│     ├─ connections/        # connection pages as JSON twins
│     ├─ case-studies/       # case-study pages (buckling section order included)
│     └─ paths.local.example.yaml  # copy to paths.local.yaml (gitignored)
├─ connections/              # connection knowledge shared by all projects
├─ memory/                   # repo-wide decisions, lessons and friction
└─ scripts/check.py          # every check, the same locally and on GitHub
```

## Tools

The agents read this repo next to the tool repos. Shared skills and agent tools (`askill`, `amem`, `arepo`, the
`agentic-skills` MCP server) and the HTML theme come from `KT-agentic-html-toolkit`, set up once per machine by
its README; no separate skill repo is needed.

## Rules

- Any data or output you judge needed may be committed; `.gitignore` keeps out only machine paths
  (`paths.local.yaml`), secrets (`.env`), environments and caches. GitHub refuses a file over 100 MB
  and warns above 50 MB: zip it or commit its JSON twin.
- HTML and JSON: every HTML output has a JSON twin extracted from the written HTML; commit the JSON
  and rebuild the HTML when needed (see AGENTS.md).
- Run `python scripts/check.py` before pushing to `main`.
