# Research: sources/arch-packaging/packages/dbus/REUSE.toml

## Purpose
REUSE compliance mapping for SPDX metadata across packaging files in this directory.

## Important symbols/config
- `version = 1`.
- Annotation set 1:
- Paths include `PKGBUILD`, `.SRCINFO`, `.nvchecker.toml`, and common packaging sidecar extensions (`*.hook`, `*.service`, etc.).
- Assigned `SPDX-FileCopyrightText = "Arch Linux contributors"` and `SPDX-License-Identifier = "0BSD"`.
- Annotation set 2:
- `*.patch` mapped to `SPDX-License-Identifier = "AFL-2.1 OR GPL-2.0-or-later"` with dbus contributors copyright.

## Dependencies
- Works with REUSE tooling and repository license review workflows.
- Semantically aligned with local `LICENSE` and upstream patch provenance.

## Integration role
Clarifies legal provenance boundaries between Arch-authored packaging material and upstream-derived patch content.

## Risks
- New files outside covered glob patterns may become non-compliant unless annotations are expanded.
- Misclassification of patch licensing could create legal ambiguity in redistribution audits.

## Study notes
- Explicit `*.patch` separation is important because patch content is derivative of upstream dbus codebase licensing.
