# Research: sources/desktop/qtbase/util/aglfn/data/REUSE.toml

Source group: `group-017465-3f879d8ee661`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/util/aglfn/data/REUSE.toml`

**Purpose**
- Declares REUSE/SPDX metadata for files in this data directory.
- Marks `aglfn.txt` as BSD-3-Clause with Adobe copyright attribution.

**Important symbols/configuration**
- `version = 1`: REUSE spec format version used by this metadata file.
- `[[annotations]]`: Per-path license annotation block.
- `path = ["aglfn.txt"]`, `precedence = "closest"`: This annotation applies directly to that file with nearest-scope precedence.
- `SPDX-FileCopyrightText`, `SPDX-License-Identifier`: Canonical licensing fields used by compliance tooling.

**Dependencies**
- Depends on REUSE-compatible scanners/tooling (and Qt/repo compliance checks) understanding TOML + SPDX fields.
- Logically coupled to `aglfn.txt`; if filename changes, annotation must be updated.

**Integration role**
- Compliance boundary for third-party glyph mapping data bundled in Qt’s `util/aglfn` data folder.
- Enables automated license audits without editing the upstream data content.

**Risks**
- Drift risk if `aglfn.txt` is replaced/renamed and `path` is not updated.
- Potential policy mismatch if broader repo licensing automation expects additional annotations beyond this single file mapping.

**Study notes**
- This file is metadata-only; no runtime behavior.
- Good anchor for tracing how Qt tracks third-party data provenance in utility subtrees.

---

## `sources/desktop/qtbase/util/aglfn/data/aglfn.txt`

**Purpose**
- Vendor copy of Adobe Glyph List For New Fonts (AGLFN) v1.7.
- Provides glyph-name ↔ Unicode-value mappings (plus character-name labels) for font/glyph processing workflows.

**Important symbols/configuration**
- Record format: `UV;GlyphName;CharacterName`.
- Comment header documents:
  - Dataset version/date (`1.7`, Nov 6, 2008).
  - Sorting rules (ASCII by glyph name, priority ordering for duplicates).
  - Inclusion/exclusion rationale (AGL-compatible names; omit problematic/PUA-centric names).
- Terminator marker: `#END`.
- Contains both standard alphabetic names (`A`, `aacute`, etc.) and legacy/symbol names (`SFxxxxxx`, `H18533`, math/box-drawing symbols).

**Dependencies**
- Pure data file; consumed by local Qt tooling under `util/aglfn` (consumer not shown in this work item).
- Semantically depends on Unicode codepoint conventions and Adobe AGL naming rules.

**Integration role**
- Acts as canonical lookup table for glyph naming normalization and Unicode mapping in font-related utility steps.
- Likely used in build-time generation/conversion scripts rather than directly at GUI runtime (inference from location under `util/.../data`).

**Risks**
- Staleness: dataset is dated (2008), so modern Unicode additions are absent.
- Historical mapping ambiguity noted in header (e.g., `Delta`, `Omega`, `mu` revisions/reversions), which can cause interoperability surprises if other tools use newer/different conventions.
- Upstream URL in header is legacy (`sourceforge.net`), so provenance refresh may require alternate source validation.
- If parser assumes strict format, malformed additions (extra semicolons, lowercase hex, missing fields) could break downstream generation.

**Study notes**
- Treat this as authoritative within this subtree unless regenerated from vetted upstream.
- For debugging glyph mismatches, first verify whether target glyph exists here and whether mapping reflects desired Unicode semantics vs compatibility symbols.

