# Research: sources/arch-packaging/packages/mkinitcpio-archiso/REUSE.toml

## Purpose
REUSE compliance manifest defining SPDX attribution/licensing defaults for packaging and auxiliary files.

## Important symbols/config
- `version = 1`
- One `[[annotations]]` block covering paths such as `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, service/unit/helper patterns
- `SPDX-FileCopyrightText = "Arch Linux contributors"`
- `SPDX-License-Identifier = "0BSD"`

## Dependencies
Consumed by REUSE/SPDX tooling to validate per-file licensing metadata without placing headers in every file.

## Integration role
Establishes permissive licensing provenance for packaging/config files in this subtree.

## Risks
- Annotation glob omissions can leave newly added file types unclassified for compliance checks.
- License context mismatch can be misunderstood if not distinguished from packaged software license in `PKGBUILD`.

## Study notes
When adding new config/script file patterns, extend `path` globs to keep REUSE checks green.
