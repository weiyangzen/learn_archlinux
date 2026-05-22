# Research: sources/arch-packaging/packages/iproute2/LICENSE

## Purpose
Repository-local license text for Arch packaging metadata/scripts in this package directory.

## Important Symbols / Config
- Copyright holder string:
  - `Copyright Arch Linux Contributors`
- Permission model matches `0BSD`-style grant:
  - Free use/copy/modify/distribute
  - Warranty disclaimer and liability exclusion

## Dependencies
Referenced by maintainers/compliance processes together with `REUSE.toml` annotations.

## Integration Role
Provides legal terms for Arch-maintained packaging files separate from upstream iproute2 source licensing.

## Risks
- If `REUSE.toml` annotations diverge from this text, compliance tooling may flag inconsistencies.
- Ambiguity can arise if users assume this file governs upstream code too.

## Study Notes
- Content aligns with `REUSE.toml` assignment of `0BSD` to packaging files.
- Upstream patch file is separately licensed in `REUSE.toml` under GPL-2.0-or-later.
