# Research: sources/arch-packaging/packages/libarchive/LICENSE

## Purpose
Repository-local licensing notice for Arch contributors’ packaging files.

## Important symbols/config
- Copyright holder: `Arch Linux Contributors`
- Grant terms correspond to permissive `0BSD`-style text (use/copy/modify/distribute with warranty disclaimer).

## Dependencies
- Referenced by compliance processes and consistent with `REUSE.toml` SPDX annotations.
- Complements package runtime license metadata in `PKGBUILD` (`BSD-2-Clause` for upstream software).

## Integration role
Documents licensing for packaging artifacts in this directory (not necessarily identical to upstream libarchive project licensing).

## Risks
- Potential confusion between packaging-file license (0BSD-like) and upstream project license (BSD-2-Clause).
- Compliance drift if `REUSE.toml` annotations and this file diverge.

## Study notes
- Warranty disclaimer language is present and explicit.
- File scope appears to be packaging repo content, not installed upstream library code.
