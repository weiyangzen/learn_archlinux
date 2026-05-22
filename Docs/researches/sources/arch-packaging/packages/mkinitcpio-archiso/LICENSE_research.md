# Research: sources/arch-packaging/packages/mkinitcpio-archiso/LICENSE

## Purpose
Repository-level license text distributed with this packaging subtree.

## Important symbols/config
- Copyright holder text: `Arch Linux Contributors`
- Grant: copy/modify/distribute with or without fee
- Warranty disclaimer: software provided "AS IS"

## Dependencies
Referenced by compliance processes and complements SPDX annotations in `REUSE.toml`.

## Integration role
Provides the full legal license body expected by consumers and packagers.

## Risks
- Potential confusion: `PKGBUILD` package license declares `GPL-3.0-or-later` for packaged software, while this file text matches permissive 0BSD-style terms for repository/packaging files.

## Study notes
Interpret this file in context: packaging metadata/files can use one license while packaged upstream content uses another.
