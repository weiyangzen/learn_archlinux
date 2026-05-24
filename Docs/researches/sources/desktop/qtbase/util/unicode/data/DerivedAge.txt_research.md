# Research: sources/desktop/qtbase/util/unicode/data/DerivedAge.txt

Source group: `group-017495-e603fb0c5562`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### File: `sources/desktop/qtbase/util/unicode/data/DerivedAge.txt`

**Purpose**
- Unicode Character Database derived property file (`DerivedAge-17.0.0`, dated 2025-07-30) mapping each assigned code point/range to its first Unicode version (“Age” property).
- Supports version-aware Unicode behavior (for example, age-based property checks in regex and text processing).

**Important symbols / configuration**
- Header metadata: Unicode version, license/terms link, and TR44/TR18 references.
- `@missing: 0000..10FFFF; Unassigned` defines default for unlisted code points.
- Per-version blocks: `# Age=V1_1` through `# Age=V17_0`.
- Entry format: `XXXX[..YYYY] ; N.N # [count] NAME..NAME`.
- Includes assigned characters plus noncharacters, surrogates, and private-use ranges per Unicode notes.

**Dependencies**
- Data dependency on upstream Unicode UCD release content/format.
- Downstream dependency from Qt Unicode tooling/parsers under `qtbase/util/unicode` that ingest UCD text files.

**Integration role**
- Canonical source for “when code point was introduced” in generated Unicode tables.
- Likely feeds property tables used by QtCore/QString/regex/unicode classification layers.

**Risks**
- Version skew: mixing this file with older/newer related UCD files can produce inconsistent generated tables.
- Parser fragility: consumers must correctly handle comments, `@missing`, huge ranges, and special assigned categories (surrogate/noncharacter/private-use).
- Semantic pitfall: `age=X` matching is cumulative (`<=X`), not “introduced exactly in X”.
- Upgrade churn: major diffs each Unicode release (here up to 17.0) can impact tests and binary table size.

**Study notes**
- Validate parser assumptions against this file’s real patterns (singletons, ranges, very large blocks, supplemental planes).
- Cross-check generated outputs with per-block `# Total code points` sanity counts.
- If upgrading Unicode in repo, treat this as a lockstep update with other UCD-derived files and regeneration scripts.

