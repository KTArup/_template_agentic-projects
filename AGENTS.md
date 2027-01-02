# Agent instructions: KT-agentic-projects

> Scope: the public starter for a new project repo; no project data here.
> Other work has its own repo: see the map in `../KT-agentic-projects/workspace/AGENTS.md`.
> HTML: start every new page with `html-new` from `../KT-agentic-html-toolkit` (app or doc page), then `html-compose` or `html-build`; code that writes pages fills templates built by html-build; always use its root theme; no own theme CSS, colours, fonts, icons or header.
> Reading files: for PDF, Word, Excel/CSV or DXF use `doc-read <file>` (from `../KT-agentic-html-toolkit`); export DWG to DXF or PDF first.

This is the one rules file for this repo. Claude Code reads it through `CLAUDE.md`; Copilot reads it
directly and through `.github/copilot-instructions.md`.

## This repo

- Engineering project knowledge, one folder per project under `projects/<code>/`: facts, evidence,
  decisions, project-only scripts, workflows, connection pages and case studies. Tool repos point here
  instead of duplicating it.
- Resolve a project code or alias in `projects/README.md` first; read a project folder only when the
  user names it, and load the `project-context` skill.
- New project: copy `projects/_TEMPLATE/` to `projects/<CODE>/` and replace every `<...>`; leave unknown
  values blank rather than guessing.
- Private repo: any data or output the owner judges needed may be committed (each file under 100 MB).
  Each project's `paths.local.yaml` (gitignored) holds this machine's paths.
- Keep facts separate from assumptions; engineering values and decisions need the engineer's approval.
- Run `python scripts/check.py` before finishing.

## HTML and JSON

- Every HTML output has a JSON twin of the same name. Write the HTML first, then extract the JSON
  from the written file's embedded data, never build it separately, so both come from one source.
- Commit the JSON; rebuild the HTML from it when a view is needed, and the round trip must give the
  same HTML. GSA model pages: `model-json` and `model-page` (KT-agentic-gsa-toolkit). Other pages:
  `html-json` and `json-html` (KT-agentic-html-toolkit). Where a page cannot be rebuilt exactly yet, commit the
  HTML too and say why.

## Branches

- Work only on your own agent branch (`claude`, `codex`, `gemini`, `ghcp` for GitHub Copilot), never on `main`; before starting and again
  before pushing, `git fetch` and `git merge origin/main` on it (pulling `main` alone is not
  enough); on a conflict, stop and tell Kiet (2 Jan 2027). It goes into `main` only after Kiet says OK (31 Dec 2026).
