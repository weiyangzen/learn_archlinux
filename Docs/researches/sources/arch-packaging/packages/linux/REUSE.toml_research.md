# Research: sources/arch-packaging/packages/linux/REUSE.toml

## Purpose
Declares REUSE-compliant SPDX annotations for packaging files in this directory.

## Important Symbols / Config
- `version = 1` (REUSE spec version marker).
- Single `[[annotations]]` block applies to many paths/patterns (`PKGBUILD`, `.SRCINFO`, `config.*`, service/unit-like files, hooks, etc.).
- Declared metadata:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
- Consumed by REUSE/SPDX compliance tooling.
- Semantically tied to `LICENSE` file content.

## Integration Role
- Provides bulk license attribution to avoid per-file header duplication.
- Ensures packaging repository files are machine-auditable for legal compliance.

## Risks
- Coverage gaps if new file types are added outside listed patterns.
- Incorrect glob scope could over- or under-apply license metadata.

## Study Notes
- Annotation list intentionally includes typical Arch packaging auxiliary files (`*.hook`, `*.tmpfiles`, `*.sysusers`, unit files).
