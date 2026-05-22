# Research: sources/arch-packaging/packages/lvm2/LICENSES/0BSD.txt

## Purpose
This file provides the permissive 0BSD license text used for Arch packaging metadata in the `lvm2` package directory. In this repository snapshot, `LICENSES/0BSD.txt` is a symlink to `../LICENSE`, so it centralizes one canonical copy of the packaging license text.

## Important symbols / config
- Copyright holder: `Arch Linux Contributors`.
- Core grant: unconditional permission to use/copy/modify/distribute with or without fee.
- Warranty/liability disclaimer: software provided "AS IS" with no merchantability/fitness guarantees.
- Encoding detail: stored as UTF-8 text (contains typographic quotes in the disclaimer).

## Dependencies
- Linked to `sources/arch-packaging/packages/lvm2/LICENSE` via symlink.
- Referenced by repository compliance metadata patterns in `sources/arch-packaging/packages/lvm2/REUSE.toml` (packaging files annotated as `0BSD`).
- Consumed by license scanners and downstream packaging/compliance workflows.

## Integration role
- Acts as the packaging-repo license for Arch-maintained files (PKGBUILD, keys, service metadata, etc.), distinct from upstream `lvm2` code licensing.
- Complements package-level runtime licensing declarations (`PKGBUILD` declares `GPL-2.0-only` and `LGPL-2.1-only` for distributed software components).

## Risks
- Symlink-sensitive tooling may miss this license if it does not resolve links.
- Normalization-sensitive compliance tools may treat UTF-8 punctuation variants as non-canonical if strict text matching is used.
- Potential confusion between packaging license (0BSD) and upstream code licenses if documentation is read out of context.

## Study notes
- This file is short and intentionally permissive; practical compliance burden is mostly attribution + preserving disclaimer text.
- Because it is symlinked, edits should be made at the target (`../LICENSE`) to keep the tree consistent.
