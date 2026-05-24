### CHUNK Notes: `sources/desktop/qtbase/tests/auto/widgets/widgets/qsplitter/extradata.txt` (partial)

**Purpose**
- This chunk is a large, disabled (`#if 0`) data table for `qsplitter` autotests.
- Header comment says it is “extra data” not yet converted because expected values (specifically “line 3 in the data”) were not computed.
- Content appears to enumerate many parameter combinations for splitter behavior validation.

**Important Symbols / Configuration**
- Repeated pattern:
  - `*t.newData("<case-id>")`
  - `<< (IntList() << ... )` x4
  - `<< <bool>`
- Likely columns by shape:
  1. Base sizes (frequently `100,100,100`)
  2. Variable test inputs (many combinations: `0/50/100/200/500`, plus larger values like `504`, `554`, `604`, etc.)
  3. A constant bound-like vector (`0,0,1000`) throughout this chunk
  4. Three-flag boolean vector (all combinations appear across blocks)
  5. Final expected pass/fail boolean (`true` for many blocks, later `false` blocks)

**Dependencies / Integration Role**
- Depends on Qt test-data machinery (`t.newData`) and an `IntList` helper type defined elsewhere in the test suite.
- Intended to plug into a data-driven test in `qsplitter` widget tests, probably as a bulk case source.
- Because it is behind `#if 0`, it is currently non-executing reference data.

**Risks / Quality Concerns**
- Very high maintenance burden: huge manual table, easy to introduce silent mistakes.
- Duplicate case IDs are visible in this partial chunk (e.g., IDs like `ok000000000013`, `ok000000000020`, etc. reappear with different values), which would be problematic if enabled.
- Typo in comment (“execpted”) and “not computed” note indicate known incompleteness.
- Chunk is truncated mid-entry, so consistency/completeness cannot be fully verified from this slice alone.

**Study Notes / Next Steps**
- In next chunk, confirm block termination (`#endif`) and whether additional datasets or metadata follow.
- Find the consuming test source to map each `IntList` column to semantic meaning.
- If revival is intended, generate this matrix programmatically and recompute expected columns instead of maintaining raw literals.
