# Research: sources/arch-packaging/packages/btrfs-progs/REUSE.toml

## Purpose
REUSE compliance manifest assigning SPDX copyright and license metadata to packaging files.

## Important symbols/config
- `version = 1`.
- Single `[[annotations]]` block covers file globs including `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, `*.install`, `*.service`, `*.timer`, `initcpio-*`, and other packaging auxiliaries.
- Sets `SPDX-FileCopyrightText = "Arch Linux contributors"`.
- Sets `SPDX-License-Identifier = "0BSD"`.

## Dependencies
- Consumed by REUSE/SPDX compliance tooling.
- Should align with `LICENSE` content and actual file ownership.

## Integration role
Provides centralized licensing attribution so individual files can remain lightweight while still machine-verifiable.

## Risks
- Missing glob coverage can leave files unannotated for compliance checks.
- Over-broad annotations can mask exceptions if any file has a different license.

## Study notes
- Coverage includes patterns not currently present in this package directory, enabling reuse of a standard Arch template.
