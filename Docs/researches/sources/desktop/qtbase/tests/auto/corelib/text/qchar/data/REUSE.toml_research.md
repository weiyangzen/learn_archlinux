# Research: sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/REUSE.toml

Source group: `group-015973-e69597fbb0b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/text/qchar/data/REUSE.toml`

**Purpose**
- Declares REUSE/SPDX metadata for files in this test data directory, specifically licensing/copyright for `NormalizationTest.txt`.

**Important symbols / configuration**
- `version = 1`: REUSE metadata format version.
- `[[annotations]]`: One annotation block.
- `path = ["NormalizationTest.txt"]`: Targets that specific file.
- `precedence = "closest"`: This annotation should apply at the nearest scope for matching.
- `SPDX-FileCopyrightText = "© 2023 Unicode®, Inc."`
- `SPDX-License-Identifier = "Unicode-3.0"`

**Dependencies**
- Depends on REUSE/SPDX tooling conventions (e.g., scanners/compliance checks that read `REUSE.toml`).
- Semantically tied to the presence of `NormalizationTest.txt` in the same directory.

**Integration role**
- Supports repository license compliance by attaching machine-readable SPDX metadata to Unicode normalization test data used by Qt’s `qchar` corelib tests.
- Likely consumed during compliance/audit workflows rather than test execution logic itself.

**Risks**
- If `NormalizationTest.txt` is renamed/moved without updating `path`, metadata may no longer apply.
- Incorrect SPDX identifier or precedence could cause compliance false positives/negatives.
- Single-file annotation means additional data files would need explicit coverage elsewhere.

**Study notes**
- Verify whether this directory also has higher-level REUSE metadata; `precedence = "closest"` implies layered resolution.
- If expanding test data, check whether each imported Unicode file needs matching SPDX annotation.

