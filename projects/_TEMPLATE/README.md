# <CODE>: <project name>

Copy this folder to `projects/<CODE>/` for a new project and replace every `<...>`. Keep facts
separate from assumptions; leave unknown values blank rather than guessing.
Check the [project index](../README.md) first: use an existing building code for its zones and
packages. Prefix only standalone workflow projects with `HTML_` or `GH_`.

| Field | Value |
|---|---|
| Code | `<CODE>` |
| Aliases | `<zones, model names, older codes>` |
| Standards | `<design codes, national annexes, client standards>` |
| Units | `<model and drawing units>` |
| Key people | `<roles; names only when the owner adds them>` |

## Files

| File | Contents |
|---|---|
| `manifest.json` | Evidence captured with `gsa-toolkit connection-knowledge` (toolkit schema; never edit by hand) |
| `evidence/` | Captured extracts; check `review` in `manifest.json` before use |
| `decisions.yaml` | Project decisions (`amem --repo projects/<CODE> add decisions <file>`) |
| `hierarchy.md` | Steel hierarchy and naming (fill from the drawings) |
| `friction.yaml` | Open project-specific tool blockers |
| `scripts/`, `tests/` | Project-only builders and scripts, and their tests |
| `workflows/` | Project-specific procedures |
| `connections/` | Connection pages as JSON twins (`json-html` or `model-page` rebuild them) |
| `case-studies/` | Project case-study pages; `buckling-case-study-template.md` gives the section order |
| `paths.local.yaml` | Gitignored machine paths; copy `paths.local.example.yaml` |
| `TEMPLATE_project_reference.md` | Connection reference template from the GSA toolkit |
