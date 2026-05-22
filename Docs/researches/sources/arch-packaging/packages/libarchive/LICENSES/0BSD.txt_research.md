# Research: sources/arch-packaging/packages/libarchive/LICENSES/0BSD.txt

## Purpose
This file provides the `0BSD`-style license text used by the Arch Linux `libarchive` packaging source tree. It defines the legal terms for use, copying, modification, and redistribution of the covered software.

## Important Symbols / Config
- File path: `sources/arch-packaging/packages/libarchive/LICENSES/0BSD.txt`
- Filesystem detail: this path is a symlink to `../LICENSE`
- Key legal grants: permission to use/copy/modify/distribute for any purpose, with or without fee
- Key disclaimer: software is provided "as is" with broad warranty and liability disclaimers

## Dependencies
- No runtime or build dependency impact.
- Legal/documentation dependency: packaging and compliance workflows may rely on this path existing in `LICENSES/`.

## Integration Role
- Acts as a canonical license reference within the package source layout.
- Supports distribution/compliance expectations where per-license files are expected under a `LICENSES` directory.

## Risks
- Because `0BSD.txt` is a symlink, moving or renaming `../LICENSE` can silently break license resolution.
- If upstream license text changes without review, downstream legal assumptions may drift.

## Study Notes
- Content is concise and standard for zero-clause BSD usage.
- Copyright holder string is `Copyright Arch Linux Contributors`.
- Practical verification checks for future audits: confirm symlink target exists and text matches expected 0BSD wording.
