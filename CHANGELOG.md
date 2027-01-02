# Changelog

## Unreleased

- Rules files (Kiet, 2 Jan 2027, every repo now and new): `AGENTS.md` is a short index of the core
  rules; the full sections moved word for word to `docs/agent-rules.md`; new `tests/test_agents_size.py` fails an always-loaded rules
  file over 8,000 characters, so a project repo started from this template keeps the shape.
- Branch rule: every agent brings the latest `main` into its own branch before starting work and
  again before pushing (`git fetch`, then `git merge origin/main` on its branch; pulling `main`
  alone is not enough) and stops to tell Kiet on a merge conflict (Kiet, 2 Jan 2027). Added to
  `AGENTS.md` and `.github/copilot-instructions.md`; no GitHub automation.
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
