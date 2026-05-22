# Research: sources/arch-packaging/packages/util-linux/REUSE.toml

## Purpose
REUSE compliance annotation mapping licensing metadata over packaging files.

## Important Symbols / Config
- `version = 1` REUSE schema.
- Single `[[annotations]]` entry with globbed paths (e.g., `PKGBUILD`, `.SRCINFO`, `keys/**`, `*.pam`, `*.rules`, `*.service`, etc.).
- Declares:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
- Works with REUSE tooling and complements `LICENSE`.

## Integration Role
Automates SPDX attribution for packaging-maintained files, reducing per-file header boilerplate.

## Risks
- Missing globs for new file types can leave files unannotated in compliance checks.
- Incorrect SPDX identifier would misreport legal status.

## Study Notes
- Coverage intentionally targets packaging artifacts rather than upstream util-linux source tree.
