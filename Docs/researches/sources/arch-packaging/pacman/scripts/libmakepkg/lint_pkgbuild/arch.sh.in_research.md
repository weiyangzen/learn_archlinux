# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/arch.sh.in

- Purpose: Validates PKGBUILD `arch` semantics for global and per-package overrides.
- Important symbols/config: `validate_arch_entries`, `validate_arch_global`, `validate_arch_override`, `lint_arch`; uses `IGNOREARCH`, `CARCH`, `pkgbase`, `pkgname`.
- Dependencies: `util/message.sh` for `error/gettext`; `util/pkgbuild.sh` for helpers like `in_array` and `get_pkgbuild_attribute`.
- Integration role: Registers `lint_arch` into `lint_pkgbuild_functions`; enforces architecture policy before split-package checks proceed.
- Risks: Uses `sort -u | wc -l` on expanded values; unusual whitespace in array entries could produce edge behavior, though invalid-char checks reduce that risk.
- Study notes: Explicitly forbids combining `any` with other architectures and ensures package-level `arch` overrides remain a subset of global `arch` (except `any`).
