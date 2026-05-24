# Research: sources/desktop/qtbase/mkspecs/REUSE.toml

Source group: `group-013729-db2dfbf0bcaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/REUSE.toml`

### Purpose
Defines REUSE compliance metadata for the `mkspecs` subtree, assigning SPDX copyright/license info to files that may not carry per-file headers.

### Important symbols / configuration
- `version = 1`: REUSE annotations format version.
- `[[annotations]]` blocks: Pattern-based metadata assignments.
- First annotation:
  - `path = [...]`: Targets plist/storyboard/xcode/configure/build-support/testserver files.
  - `precedence = "closest"`: Nearest matching annotation wins when overlaps occur.
  - `comment = "build system"`: Classification/context.
  - `SPDX-FileCopyrightText = "Copyright (C) The Qt Company Ltd."`
  - `SPDX-License-Identifier = "BSD-3-Clause"`
- Second annotation:
  - `path = ["modules/README"]`
  - `comment = "documentation"`
  - `SPDX-License-Identifier = "LicenseRef-Qt-Commercial OR GFDL-1.3-no-invariants-only"`

### Dependencies
- Consumed by REUSE/SPDX tooling (e.g., `reuse lint`) and CI/license-audit processes.
- Depends on path-glob matching behavior and annotation precedence rules in REUSE spec/tooling.

### Integration role
Acts as a licensing control point for non-code/build-system assets under `mkspecs`, ensuring legal metadata is machine-readable without editing each asset file.

### Risks
- Glob ambiguity (`"**.plist*"` in particular) may unintentionally over/under-match depending on tool glob semantics.
- `precedence = "closest"` can produce surprising results if additional nested REUSE files are added later.
- Mixed licensing (`LicenseRef-Qt-Commercial OR GFDL-1.3...`) on `modules/README` requires downstream consumers to understand nonstandard `LicenseRef` handling.

### Study notes
- Verify this file against current REUSE spec expectations for glob syntax (`**.plist*` vs `**/*.plist*`).
- Check whether any new files in `mkspecs` lack coverage and should be added to annotations.
- Confirm organization-wide handling of `LicenseRef-Qt-Commercial` in compliance pipelines.

