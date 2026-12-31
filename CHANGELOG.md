# Changelog

## Unreleased

- `module.yaml` names its owner, as every module must (`arepo check` refused it without).
- Branch rule (Kiet, 31 Dec 2026): each agent works on its own branch, `claude`, `codex` or `gemini`,
  never on `main`; it merges the latest `origin/main` into its branch before starting and pushes only
  there. Work goes into `main` only after Kiet says OK. Replaces "push straight to `main`". The
  checks workflow now also runs on pushes to those branches.

## 1.0.0

- First template: project folder layout, rules, checks.
