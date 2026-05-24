# Research: sources/desktop/qtbase/tests/auto/corelib/io/qurluts46/testdata/REUSE.toml

Source group: `group-015243-4c5eb373b6fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qurluts46/testdata/REUSE.toml`

- **Purpose**: Declares REUSE-compliant licensing metadata for the entire `testdata` subtree used by Qt URL/UTS #46 tests.
- **Important symbols/configuration**:
  - `version = 1`: REUSE metadata format version.
  - `[[annotations]]`: One annotation block applied broadly.
  - `path = ["*"]`: Matches all files in this directory scope.
  - `precedence = "closest"`: Nearest `REUSE.toml` should win when multiple annotations could apply.
  - `SPDX-FileCopyrightText = "© 2023 Unicode®, Inc."`
  - `SPDX-License-Identifier = "Unicode-3.0"`
- **Dependencies**: Consumed by REUSE/SPDX tooling in compliance checks; not a runtime dependency for Qt code.
- **Integration role**: Ensures Unicode test corpus files are correctly attributed and licensed, enabling automated license validation in CI/release workflows.
- **Risks**:
  - Broad `["*"]` scope can mislabel newly added files if they require different licensing.
  - If moved/copied without this file, downstream compliance may fail.
  - Unicode license terms (`Unicode-3.0`) must remain compatible with repository policy.
- **Study notes**:
  - This is compliance metadata, not functional test logic.
  - `precedence = "closest"` implies local overrides are expected/allowed in deeper paths if needed.
  - Any future per-file exceptions should be added via narrower annotation paths rather than editing unrelated test content.

