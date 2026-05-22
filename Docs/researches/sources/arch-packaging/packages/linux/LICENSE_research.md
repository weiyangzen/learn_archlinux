# Research: sources/arch-packaging/packages/linux/LICENSE

## Purpose
Repository/package-level license text for packaging-side files in this directory.

## Important Symbols / Config
- Copyright holder: `Arch Linux Contributors`.
- License grant and disclaimer text corresponds to `0BSD` style terms.

## Dependencies
- Referenced by compliance workflows and by `REUSE.toml` SPDX annotations.

## Integration Role
- Supplies human-readable legal text matching SPDX markers used in metadata.
- Clarifies that packaging scripts/config (not Linux kernel code itself) are under permissive terms.

## Risks
- Confusion risk with upstream kernel licensing if scope is not understood.
- If SPDX annotations diverge from this text, compliance checks may flag inconsistencies.

## Study Notes
- The file content aligns with `REUSE.toml` declaring `SPDX-License-Identifier = "0BSD"` for packaging assets.
