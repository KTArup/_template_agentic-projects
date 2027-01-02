# Agent rules in detail

Full rules behind the short index in [AGENTS.md](../AGENTS.md), moved here word for word on
2 Jan 2027 (Kiet) so `AGENTS.md` stays a short list of the core rules. Every agent follows these
rules; read the section for the area you work in before starting. Paths are from the repo root.
Where this file and `AGENTS.md` disagree, the stricter rule wins; tell Kiet. Add new detail here
or in a skill, not in `AGENTS.md`.

## HTML and JSON

- Every HTML output has a JSON twin of the same name. Write the HTML first, then extract the JSON
  from the written file's embedded data, never build it separately, so both come from one source.
- Commit the JSON; rebuild the HTML from it when a view is needed, and the round trip must give the
  same HTML. GSA model pages: `model-json` and `model-page` (KT-agentic-gsa-toolkit). Other pages:
  `html-json` and `json-html` (KT-agentic-html-toolkit). Where a page cannot be rebuilt exactly yet, commit the
  HTML too and say why.
