---
name: project-context
description: "Load the facts and files of one engineering project before working on it. Use when the user names a project code or alias listed in `projects/README.md` or asks about a project's members, connections, hierarchy, decisions or case studies."
---

# Project context

Created by: Kiet Tran

Load only the project information needed for the current task. Project files may
contain client-sensitive details and are separate from the shared tool repos.

## Workflow

1. Resolve the user's project code or alias from `projects/README.md`. If it is
   ambiguous, do not infer; identify the ambiguity before using project data.
   A building's zones stay under its code. For standalone workflows, resolve
   older names to the indexed `HTML_` or `GH_` folder, not a new project.
2. Read `projects/<CODE>/README.md`, then only the evidence, decisions,
   hierarchy, workflow or scripts required for the task. For cross-repo work use
   `amem search <words> --workspace "<workspace-file>" --project <CODE>` with the
   actual multi-root workspace. Results include archives: confirm the owner and
   supersession with `amem --repo <owner-folder> show <ID>`. This is read-only;
   never scan all projects to make up for a missing match.
3. Use `projects/<CODE>/paths.local.yaml` for local model and source paths.
   Resolve relative paths from the project. `history` is a read-only snapshot;
   `not sort` is unclassified and not a source. If `models` or `project_drive`
   is null, do not assume a current model. Commit a model, drawing or output only
   when the owner wants it in the repo (README), each file under GitHub's 100 MB limit.
4. Write project outputs to paths configured in `paths.local.yaml` or to the
   project folder here, never to a shared tool repo. An HTML output is committed
   as its JSON twin (AGENTS.md, HTML and JSON). If the destination is unclear,
   ask before publishing. Local `intermediate` and `outputs` are working folders,
   not approved issues.
5. Record project decisions with
   `amem --repo projects/<CODE> add decisions <file>`. Preserve existing
   decisions and their history.
6. Treat evidence as read-only. Report its source and limits, and distinguish
   verified facts from assumptions or engineering judgments.

For project-specific procedures, consult that project's `workflows/` folder;
for executable utilities, use its `scripts/` folder. Do not start Rhino or
Grasshopper unless the user explicitly requests it.
