# Research: sources/arch-packaging/packages/e2fsprogs/REUSE.toml

## Purpose
REUSE compliance mapping for packaging files, declaring SPDX copyright and license metadata in a centralized annotation format.

## Important Symbols/Config
- `version = 1` REUSE manifest format.
- One `[[annotations]]` block covering path globs including `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, service/pam/hook-related file patterns, etc.
- Declares:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
- Depends on REUSE tooling conventions and SPDX identifiers.
- Semantically linked to local permissive `LICENSE` file.

## Integration Role
Standardizes licensing metadata for non-upstream packaging files to simplify legal auditing and automated compliance checks.

## Risks
- Broad glob patterns may miss newly introduced atypical filenames if they fall outside listed patterns.
- Possible misunderstanding with upstream project licenses unless readers separate packaging metadata licensing from distributed software licenses.

## Study Notes
- Annotation set is packaging-oriented and intentionally wide for common Arch packaging sidecar files.
- Good indicator that this directory participates in a repo-wide REUSE process.
