# Research: sources/arch-packaging/pacman/scripts/libmakepkg/lint_pkgbuild/options.sh.in

- Purpose: Validates `options` entries against known build/packaging options.
- Important symbols/config: `lint_options`; accepted set is `packaging_options[@]` and `build_options[@]`, with optional `!` negation.
- Dependencies: `util/pkgbuild.sh` for split-function extraction; `util/message.sh` for diagnostics.
- Integration role: Prevents unknown options from being accepted in PKGBUILD global or package-level overrides.
- Risks: Validation depends on externally defined option lists; adding new options requires upstream list updates to avoid false errors.
- Study notes: Aggregates global and per-package options before validation, so conflicts are surfaced in a single lint phase.
