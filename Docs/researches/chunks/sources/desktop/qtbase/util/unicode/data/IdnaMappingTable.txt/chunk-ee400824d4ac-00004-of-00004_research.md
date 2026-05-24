### `sources/desktop/qtbase/util/unicode/data/IdnaMappingTable.txt` (chunk `...00004-of-00004`)

**Purpose**
- This tail chunk defines IDNA handling classes for high-plane Unicode ranges near the end of scalar space, then closes with a full-count sanity line (`# Total code points: 1114112`).

**Important symbols / configuration in this chunk**
- Mapping status values used here:
  - `disallowed`: most ranges in this excerpt.
  - `ignored`: only `E0100..E01EF` (Variation Selector-17..256).
- Notable ranges:
  - Tag-related code points (`E0020..E007F`) are `disallowed`.
  - Supplementary variation selectors (`E0100..E01EF`) are `ignored`.
  - Private-use planes and noncharacters (`F0000..10FFFF` subsets) are `disallowed`.
- Comment metadata encodes Unicode version/origin hints (`# 2.0`, `# 3.1`, `# 4.0`, `# NA`) and descriptive names.

**Dependencies**
- Depends on consumers that parse this table format (`range ; status # metadata`).
- Semantics depend on Unicode code point taxonomy (private-use, noncharacters, tag chars, variation selectors).

**Integration role**
- Acts as authoritative policy data for IDNA normalization/validation logic in the Unicode tooling path of Qt (`util/unicode/data`), specifically for rejecting or dropping non-domain-safe code points in supplementary planes.

**Risks**
- Misinterpreting `ignored` vs `disallowed` can change label processing behavior.
- Unicode/version drift: if upstream IDNA/Unicode data changes, stale table data can cause interoperability or security inconsistencies.
- Off-by-one/range parse bugs are high-impact here because ranges are very large and boundary-heavy (`...FFFE`, `...FFFF`).

**Study notes**
- This chunk appears to be the file terminus and provides a coverage checksum (`1114112` = full Unicode scalar range size including surrogates/code space accounting used by this dataset).
- Useful verification point: parser should ensure contiguous policy coverage across the entire code space and preserve exact range boundaries/comments.
