# Research: sources/arch-packaging/packages/nftables/LICENSES/0BSD.txt

## Purpose
This file provides the 0BSD license text used by the Arch Linux `nftables` packaging subtree for license compliance and redistribution terms. In this repository snapshot, it is exposed through `LICENSES/0BSD.txt` as a symlink to the package-level `LICENSE` file.

## Important Symbols / Config
- Path: `sources/arch-packaging/packages/nftables/LICENSES/0BSD.txt`
- File kind: symbolic link
- Symlink target: `../LICENSE`
- Effective content: Arch Linux Contributors 0BSD grant and warranty disclaimer.
- Declared size in manifest/content check: 646 bytes (target text content).
- Link metadata observed: link inode size 10 bytes (`../LICENSE`).

## Dependencies
- Direct dependency: `sources/arch-packaging/packages/nftables/LICENSE` (target file containing actual text).
- Packaging compliance context: `REUSE.toml`, `PKGBUILD`, and `.SRCINFO` in the same package directory likely consume or reference license identity for distribution metadata.

## Integration Role
- Serves as the canonical license artifact under a `LICENSES/` layout expected by REUSE-oriented tooling.
- Keeps license text de-duplicated by linking to `../LICENSE` while preserving a conventional SPDX-style filename (`0BSD.txt`).

## Risks
- Symlink fragility: if directory structure changes, `../LICENSE` may break and tooling that expects a readable `LICENSES/0BSD.txt` could fail.
- Compliance drift risk: if `LICENSE` is edited without synchronized metadata updates (e.g., REUSE descriptors), declared license identity may diverge from intent.

## Study Notes
- The text matches a standard 0BSD-style permissive grant plus broad warranty/liability disclaimer.
- This manifest entry is readable text via symlink resolution, not a binary/unreadable asset.
