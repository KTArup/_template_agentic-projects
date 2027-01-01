# Changelog

## Unreleased

- Branch rule: GitHub Copilot gets its own branch, `ghcp` (Kiet, 2 Jan 2027), now listed in
  `AGENTS.md`, `CONTRIBUTING.md`, `.github/copilot-instructions.md` and the checks workflow. Not
  `copilot`: Copilot's coding agent on GitHub makes `copilot/...` branches, and Git cannot hold a
  `copilot` branch beside them.
- `module.yaml` names its owner, as every module must (`arepo check` refused it without).
- Branch rule (Kiet, 31 Dec 2026): each agent works on its own branch, `claude`, `codex` or `gemini`,
  never on `main`; it merges the latest `origin/main` into its branch before starting and pushes only
  there. Work goes into `main` only after Kiet says OK. Replaces "push straight to `main`". The
  checks workflow now also runs on pushes to those branches.

## 1.0.0

- First template: project folder layout, rules, checks.
