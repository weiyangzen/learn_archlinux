# Research: sources/arch-packaging/mkinitcpio-archiso/CONTRIBUTING.rst

## Purpose
Defines contribution workflow expectations: licensing, formatting/linting, changelog discipline, and merge policy.

## Important symbols/config
- Contributions are under `GPL-3.0-or-later`.
- Editor setup should follow top-level `.editorconfig`.
- Validation command: `make check` (shellcheck + shfmt).
- Requires changelog entries in unreleased top section of `CHANGELOG.rst` for adds/changes/removals.
- Signed-commit policy:
  - external contributors are not required to sign commits.
  - maintainers may rebase MRs.
  - default branch tip must be signed by maintainers.
  - external contributions merged with signed `--no-ff` merge commit.

## Dependencies
- Depends on `Makefile` targets and lint toolchain.
- Depends on maintainers’ PGP signing and GitLab merge process.

## Integration role
Operational contract for accepting changes while preserving release traceability and cryptographic trust in default branch history.

## Risks
- Policy could be misread by contributors expecting mandatory commit signing.
- Strict changelog requirement can be missed in drive-by contributions without CI/pipeline enforcement.

## Study notes
- Document is short but clear; major governance signal is “signed default branch tip” rather than universally signed individual commits.
