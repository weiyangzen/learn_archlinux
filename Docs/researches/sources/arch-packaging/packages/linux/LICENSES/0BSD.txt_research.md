# Research: sources/arch-packaging/packages/linux/LICENSES/0BSD.txt

## Purpose
Provides the canonical `0BSD` license text for the Arch Linux `packages/linux` packaging repository, satisfying machine-readable licensing layout under `LICENSES/`.

## Important symbols/config
- License grant: permits use, copy, modify, and distribution "for any purpose with or without fee".
- Warranty/liability disclaimer: software is provided "AS IS" with broad exclusion of direct/indirect/consequential damages.
- File-system mapping detail: `LICENSES/0BSD.txt` is a symlink to `../LICENSE`, so the same text is exposed via both conventional and SPDX-style locations.

## Dependencies
- `sources/arch-packaging/packages/linux/REUSE.toml` declares `SPDX-License-Identifier = "0BSD"`, which depends on this text being present in `LICENSES/`.
- REUSE tooling and downstream compliance checks rely on this file path pattern.

## Integration role
Acts as legal/compliance metadata in the package source tree rather than runtime code. It supports SPDX/REUSE conformance for packaging assets in the `linux` package repository.

## Risks
- Because this path is a symlink, edits to `LICENSE` change `LICENSES/0BSD.txt` content implicitly; accidental drift can affect compliance checks.
- If the symlink is not preserved by archive/export tooling, automated license scanners may report missing `0BSD` text.

## Study notes
- Content matches the short `0BSD` form with an Arch Linux copyright line.
- Although package `PKGBUILD` declares `GPL-2.0-only` for the kernel package output, this file documents licensing for repository/material context where `0BSD` is used in REUSE metadata.
