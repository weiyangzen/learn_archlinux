# Research: sources/arch-packaging/packages/systemd/REUSE.toml

## Purpose
REUSE compliance mapping for SPDX copyright/license metadata across packaging files.

## Important symbols/config
- First annotation applies `SPDX-License-Identifier = "0BSD"` to broad packaging file globs and named files.
- Second annotation assigns patch file `0001-Use-Arch-Linux-device-access-groups.patch` to `LGPL-2.1-or-later` with `systemd contributors` copyright.

## Dependencies
- Interacts with REUSE/SPDX tooling and repository license policy.

## Integration role
- Makes licensing machine-readable, separating Arch-authored packaging artifacts from upstream-derived patch content.

## Risks
- Missing path coverage or wrong SPDX IDs can break compliance checks.

## Study notes
- Explicitly includes hidden files `.SRCINFO` and `.nvchecker.toml` in 0BSD annotation scope.
