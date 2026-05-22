# Research: sources/arch-packaging/packages/efibootmgr/REUSE.toml

## Purpose
REUSE compliance configuration declaring licensing/copyright metadata for packaging files through path annotations.

## Important symbols/config
- `version = 1`
- One `[[annotations]]` block covers paths including `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, service/unit/install patterns, and `keys/**`
- Declared metadata:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
Depends on REUSE tooling/conventions and presence of matching license text in `LICENSE`.

## Integration role
Automates legal metadata inheritance across common Arch packaging file patterns to keep licensing audits consistent and low-maintenance.

## Risks
- Files outside listed glob patterns may miss SPDX attribution if added later without updating annotations.
- Includes `README.md` pattern even if absent in this directory now; future additions are covered, but current absence may confuse reviewers unless understood as template-style coverage.

## Study notes
- Annotation strategy favors broad reusable globs for package directories with heterogeneous support files.
