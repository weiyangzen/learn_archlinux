# Research: sources/arch-packaging/packages/mkinitcpio/LICENSE

## Purpose
Repository/package-level licensing notice text used for distribution compliance in this packaging subtree.

## Important Symbols / Config
- Copyright:
  - `Copyright Arch Linux Contributors`
- License terms correspond to permissive `0BSD`-style grant:
  - permission to use/copy/modify/distribute for any purpose with/without fee.
  - broad warranty/liability disclaimer.

## Dependencies
Referenced by human/legal review and aligned with SPDX annotations in `REUSE.toml` for many packaging files.

## Integration Role
Provides legal provenance for packaging artifacts maintained by Arch contributors (distinct from upstream mkinitcpio code licensing on patched content).

## Risks
- Potential confusion because `PKGBUILD` package metadata advertises `GPL-2.0-only` for the software package, while this file covers packaging repository content provenance.
- Compliance audits must read in conjunction with `REUSE.toml` path-level annotations.

## Study Notes
- This file is short and canonical; wording matches standard warranty disclaimer template.
- Use `REUSE.toml` to resolve per-file license granularity.
