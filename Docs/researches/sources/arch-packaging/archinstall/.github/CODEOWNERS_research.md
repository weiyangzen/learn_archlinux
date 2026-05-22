# Research: sources/arch-packaging/archinstall/.github/CODEOWNERS

## Purpose
Defines GitHub CODEOWNERS rules for the `archinstall` repository so pull requests touching matched paths automatically request review from specific maintainers.

## Important symbols / config
- Global rule: `* @Torxed`
- Path-specific overrides:
  - `/PKGBUILDs/ @grazzolini`
  - `/PKGBUILD @grazzolini`
- Comment references GitHub CODEOWNERS documentation and indicates intent for PKGBUILD ownership routing.

## Dependencies
- Depends on GitHub's CODEOWNERS feature semantics.
- Effective only when file is located at a recognized CODEOWNERS path (`.github/CODEOWNERS` is valid).

## Integration role
- Governance layer in repository operations.
- Bridges source changes to reviewer assignment in PR workflows, especially package build scripts.

## Risks
- Single-owner global rule can create review bottlenecks if unavailable.
- Ownership drift risk if maintainers change but mapping is not updated.
- Narrow PKGBUILD targeting may miss related packaging files outside the exact matched paths.

## Study notes
- File is short and policy-oriented (237 bytes, ASCII text).
- Uses root-anchored path rules (`/PKGBUILD*`) that are explicit and easy to audit.
- Indicates special handling for Arch packaging artifacts via `@grazzolini`.
