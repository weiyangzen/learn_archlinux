# Research: sources/arch-packaging/packages/openssl/REUSE.toml

## Purpose
Declares SPDX licensing metadata for files in this package directory under REUSE compliance rules.

## Important Symbols / Config
- `version = 1` (REUSE spec file format indicator).
- Annotation set 1:
  - Targets packaging/control files (`PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, service/hook patterns, etc.).
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`.
  - `SPDX-License-Identifier = "0BSD"`.
- Annotation set 2:
  - Target: `ca-dir.patch`.
  - Copyright attributed to OpenSSL contributors.
  - License: `Apache-2.0`.

## Dependencies
Depends on REUSE tooling and consistent path pattern coverage.

## Integration Role
Provides machine-readable legal provenance for mixed-origin packaging assets.

## Risks
- New files may be unannotated if they do not match existing glob patterns.
- Misattribution of patch origin/license would create compliance issues.

## Study Notes
- Clear split between Arch-maintained packaging metadata and upstream-derived patch content.
