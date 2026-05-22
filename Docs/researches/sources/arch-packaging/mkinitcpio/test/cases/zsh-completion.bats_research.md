# Research: sources/arch-packaging/mkinitcpio/test/cases/zsh-completion.bats

## Purpose
Mirrors the bash completion test to verify `_detect_kver` behavior in the zsh completion script load path (`./shell/_mkinitcpio`).

## Important symbols and config
- `shopt -s extglob`: required for architecture glob matching in test logic.
- `setup()`: sources `./shell/_mkinitcpio` with tolerant `|| true` behavior.
- Single test `@test "_detect_kver"`:
  - Builds synthetic kernel version banner.
  - Prepends `Linux version` on non-x86 host arches.
  - Uses `__gen_test_kernel` and asserts extracted release `6.0.9-arch1-1`.

## Dependencies
- Bats runtime and libs: `bats-assert`, `bats-support`.
- Shared helper loader `../helpers/common`.
- Completion script under test: `./shell/_mkinitcpio`.
- Host command `uname`.

## Integration role
- Ensures completion-layer kernel parsing consistency across shell variants.
- Prevents divergence between zsh completion behavior and base mkinitcpio version-detection expectations.

## Risks and edge observations
- Minimal scope: one happy-path sample per architecture branch.
- Source-time failures can be muted by `|| true` until assertion phase.

## Study notes
- File structure intentionally parallels `bash-completion.bats`; keep both in sync when adjusting `_detect_kver` expectations.
