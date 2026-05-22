# Research: sources/arch-packaging/packages/bash/REUSE.toml

## Purpose
REUSE compliance annotation file mapping packaging assets to SPDX copyright/license metadata.

## Important symbols/config
- `version = 1`
- Single `[[annotations]]` block with `path` glob list covering package control files and shell profile templates.
- Declares:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
- Consumed by REUSE tooling and downstream license audits.

## Integration role
Provides batch license attribution for many files without per-file headers.

## Risks
- Missing paths/glob drift can leave files unannotated.
- Can be misread as upstream bash license declaration; it covers packaging files.

## Study notes
- Includes broad wildcard classes (`*.service`, `*.hook`, etc.) even if absent now, likely template-consistent with other packages.
