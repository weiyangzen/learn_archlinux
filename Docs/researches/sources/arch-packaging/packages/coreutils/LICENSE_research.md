# Research: sources/arch-packaging/packages/coreutils/LICENSE

## Purpose
Repository-level license text for packaging files in this directory, granting permissive reuse rights for the Arch-maintained packaging scripts/metadata.

## Important symbols/config
- Copyright holder: `Arch Linux Contributors`
- License terms match 0BSD-style grant:
  - Permission to use/copy/modify/distribute for any purpose with or without fee
  - Warranty disclaimer and liability exclusion

## Dependencies
No runtime/build dependency impact; this is legal metadata for packaging-source reuse.

## Integration role
Works with `REUSE.toml` annotations to establish SPDX-compliant licensing of packaging artifacts distinct from upstream coreutils code licensing.

## Risks
- Potential confusion between packaging license (permissive) and packaged software license (`GPL-3.0-or-later`/`GFDL-1.3-or-later`).
- If files are added without matching REUSE annotations, compliance tooling may flag inconsistencies.

## Study notes
This license governs the Arch packaging repository content, not the coreutils binaries/source license obligations shipped to end users.
