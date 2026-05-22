# Research: sources/arch-packaging/packages/arch-install-scripts/REUSE.toml

## Purpose
Defines REUSE SPDX annotations for packaging-related files in this directory tree.

## Important symbols/config
- `version = 1`
- One `[[annotations]]` block targets paths including `PKGBUILD`, `README.md`, `.SRCINFO`, `.nvchecker.toml`, and common packaging unit/install file globs.
- Declared metadata:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
Used by REUSE compliance tooling (`reuse lint`, SPDX scanners) and project policy checks.

## Integration role
Provides bulk file-level licensing metadata for packaging/control files, reducing per-file header duplication.

## Risks
- Annotation path list must be maintained as new packaging files are added, or compliance gaps emerge.
- Coexists with package license declaration (`GPL-2.0-only`) for distributed software; teams must distinguish packaging-file vs upstream-software licensing scopes.

## Study notes
- Presence of `.SRCINFO` and `.nvchecker.toml` in scope confirms these maintenance files are intentionally treated as `0BSD`-licensed packaging artifacts.
