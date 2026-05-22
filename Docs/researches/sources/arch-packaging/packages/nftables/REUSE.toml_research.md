# Research: sources/arch-packaging/packages/nftables/REUSE.toml

## Purpose
REUSE compliance mapping that assigns copyright and SPDX license metadata to packaging files.

## Important Symbols / Config
- `version = 1`.
- One annotation block covering key packaging file globs (`PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, `*.install`, `*.service`, etc.).
- Declares:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
- Depends on REUSE-compatible tooling and matching file inventory in repository.
- Coexists with `LICENSE` text in directory.

## Integration Role
Centralized compliance metadata to reduce per-file license headers and simplify automated license audits.

## Risks
- New file types not covered by listed globs may become non-compliant.
- Potential mismatch if declared SPDX identifier differs from intent of specific files.

## Study Notes
- Coverage includes both current files and broader reusable patterns (`*.socket`, `*.timer`, etc.), suggesting template-driven packaging practices.
