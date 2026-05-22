# Research: sources/arch-packaging/packages/iana-etc/REUSE.toml

## Purpose
Declares REUSE SPDX annotations for packaging files in this directory to standardize licensing metadata.

## Important Symbols / Config
- `version = 1` (REUSE spec format indicator).
- Single `[[annotations]]` block targets common packaging artifacts (`PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, service/unit/install hooks, etc.) including `iana-versioned.sh` and `license-from-upstream`.
- Declares:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
- Depends on REUSE tooling expectations and path globs.
- Should remain synchronized with actual files in package directory.

## Integration Role
Provides machine-readable licensing attribution so audits and CI checks can validate compliance quickly.

## Risks
- Broad glob may over-apply 0BSD to files whose legal status differs (notably upstream-origin statements) unless intentionally curated.
- Missing new file patterns could create compliance gaps.

## Study Notes
- Presence of explicit entry for `license-from-upstream` indicates maintainers intentionally classify repository copy under Arch contribution licensing context.
