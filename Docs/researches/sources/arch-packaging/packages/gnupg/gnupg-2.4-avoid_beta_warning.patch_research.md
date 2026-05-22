# Research: sources/arch-packaging/packages/gnupg/gnupg-2.4-avoid_beta_warning.patch

## Purpose
Stop autoreconf-built trees from self-identifying as development/beta builds when not in git metadata context.

## Important Symbols/Config
- Patches `autogen.sh`:
  - disables `.git` detection branch (`if false; then`)
  - forces `beta=no`, empty `tmp`, and non-beta fallback in non-git mode.
- Debian-origin patch source noted in header.

## Dependencies
- Upstream autogen version computation logic.

## Integration Role
Prevents misleading "THIS IS A DEVELOPMENT VERSION" warnings in downstream packaged binaries.

## Risks
- Coarse override of git-detection logic may mask legitimate dev-build state in some build setups.

## Study Notes
- Pure packaging polish patch with long downstream reuse history.
