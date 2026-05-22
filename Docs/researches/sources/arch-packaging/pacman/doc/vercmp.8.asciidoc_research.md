# Research: `sources/arch-packaging/pacman/doc/vercmp.8.asciidoc`

## Purpose
Manual for `vercmp`, a utility that compares two package version strings and outputs integer ordering.

## Important Symbols / Config
- Return semantics: `<0`, `0`, `>0`
- Documents alphanumeric and numeric ordering rules
- Epoch precedence model: `epoch:version-rel`
- `pkgrel` comparison nuance: only compared when present on both inputs

## Dependencies
- Shares versioning semantics with pacman/makepkg dependency resolution.

## Integration Role
Small but foundational utility for scripting and validating pacman-style version behavior.

## Risks
- Misunderstanding `pkgrel` comparison rules can cause incorrect script assumptions.

## Study Notes
- Includes practical examples demonstrating epoch dominance and mixed-format comparisons.
