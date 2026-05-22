# Research: sources/arch-packaging/packages/base-devel/REUSE.toml

## Purpose
REUSE compliance configuration providing SPDX annotations for packaging files in this directory.

## Important Symbols and Config
- `version = 1`
- `[[annotations]]` applies to explicit and globbed paths:
  - `PKGBUILD`, `README.md`, `keys/**`, `.SRCINFO`, `.nvchecker.toml`, and several `*.install`/systemd/pam/tmpfiles/logrotate/hook globs.
- SPDX metadata:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
- Consumed by REUSE/SPDX compliance tools in QA and release/legal pipelines.
- Depends on path patterns matching actual repository files for complete coverage.

## Integration Role
Centralizes per-file licensing defaults for packaging artifacts, reducing repeated headers and enabling automated license verification.

## Risks
- Pattern gaps can leave files unannotated and fail compliance checks.
- Potential interpretation conflict with `PKGBUILD`/`.SRCINFO` package `license=('GPL')` metadata if reviewers do not distinguish package metadata from repository file licensing.

## Study Notes
- Annotation scope intentionally covers common Arch packaging companion files.
- Confirms repository content is treated as `0BSD`-licensed packaging data.
