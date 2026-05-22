# Research: sources/arch-packaging/archinstall/.github/workflows/bandit.yaml

## Purpose
Runs Bandit static security scanning for Python code on every push and pull request.

## Important Symbols / Config
- Trigger: `on: [push, pull_request]`.
- Job: `bandit` on `ubuntu-latest` inside `archlinux/archlinux:latest` container.
- Key steps:
  - Checkout via pinned `actions/checkout` commit.
  - Install `bandit` with `pacman --noconfirm -Syu bandit`.
  - Scan command: `bandit -r archinstall || exit 0`.

## Dependencies
- GitHub Actions runner + Arch Linux container runtime.
- Arch package repo availability for `bandit`.
- Repository path `archinstall/` must exist.

## Integration Role
Provides security lint visibility in CI but is currently non-blocking due to explicit success fallback.

## Risks
- `|| exit 0` suppresses failures, so findings do not fail CI.
- Full system upgrade (`-Syu`) can add run-to-run variability.

## Study Notes
- Action pinning is used for checkout (good supply-chain hygiene).
- If strict enforcement is desired, remove the `exit 0` fallback.
