# Research: `sources/arch-packaging/packages/licenses/REUSE.toml`

## Purpose
REUSE compliance manifest declaring default copyright and SPDX license metadata for packaging-related files in this directory.

## Important Symbols / Config
- `version = 1`
- One `[[annotations]]` block with `path` glob list including:
  - `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, `README.md`
  - common packaging auxiliaries (`*.install`, `*.service`, `*.hook`, etc.)
  - directories like `keys/**`
- Declared metadata:
  - `SPDX-FileCopyrightText = "Arch Linux contributors"`
  - `SPDX-License-Identifier = "0BSD"`

## Dependencies
- Consumed by REUSE/SPDX compliance tooling.
- Expected to match actual `LICENSE` content and file inventory.

## Integration Role
Establishes baseline licensing attribution for package-maintainer artifacts, reducing need for per-file SPDX headers.

## Risks
- Globs include files that may not exist yet; future added files outside patterns may become unlabeled.
- Case/style mismatch (`Contributors` vs `contributors`) is minor but can matter for strict metadata normalization.

## Study Notes
- This is policy metadata, not build logic; it supports legal/compliance automation in repository CI or audits.
