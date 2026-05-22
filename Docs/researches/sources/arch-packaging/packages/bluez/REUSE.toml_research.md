## Purpose
REUSE specification mapping that declares SPDX licensing metadata for packaging-managed files in this directory.

## Important Symbols And Config
- `version = 1` (REUSE TOML schema version).
- Single `[[annotations]]` block applies to path globs including:
  - `PKGBUILD`, `README.md`, `.SRCINFO`, `.nvchecker.toml`
  - config/service patterns (`*.service`, `*.socket`, `*.timer`, `*.modprobe`, etc.)
  - key material and policy files (`keys/**`, `*.pam`, `*.tmpfiles`, `*.sysusers`, etc.).
- Uniform attribution and license:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`.

## Dependencies
- Depends on REUSE/SPDX tooling to interpret annotations.
- Works in tandem with local `LICENSE` text and package repository compliance checks.

## Integration Role
- Standardizes legal metadata across many packaging artifact types without per-file headers.
- Reduces maintenance overhead for frequent packaging/config changes while keeping attribution consistent.

## Risks
- Glob omissions can leave new file types unannotated.
- Broad glob coverage may incorrectly label files if mixed-license assets are introduced later.

## Study Notes
- After adding new non-matching extensions, update `path` globs immediately.
- This file describes packaging-layer licensing, not necessarily upstream BlueZ code licensing.
