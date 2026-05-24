# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qsplitter/extradata.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/widgets/widgets/qsplitter/extradata.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/widgets/widgets/qsplitter/extradata.txt/chunk-6a820f970bbc-00001-of-00002_research.md` |
| 2 | 262144-519812 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/widgets/widgets/qsplitter/extradata.txt/chunk-6a820f970bbc-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6a820f970bbc-00001-of-00002`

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

### Chunk 2: `chunk-6a820f970bbc-00002-of-00002`

## CHUNK: `sources/desktop/qtbase/tests/auto/widgets/widgets/qsplitter/extradata.txt` (partial tail)

### Purpose
- This chunk is part of a large, disabled (`#if 0 ... #endif`) legacy data block of `QTest::newData(...)` rows for `QSplitter::setSizes` behavior.
- File header states it is “extra data” that still needs conversion and that expected values are not computed.

### Important symbols / configuration in this chunk
- Row shape matches `setSizes_data()` schema used in `tst_qsplitter.cpp`:
  1. `minimumSizes` (`IntList`)
  2. `splitterSizes` (`IntList`)
  3. `expectedSizes` (`IntList`)
  4. `collapsibleStates` (`IntList<bool-like>`)
  5. `childrenCollapse` (`bool`)
- In this chunk:
  - `minimumSizes` is consistently `(100,100,100)`.
  - `expectedSizes` is consistently `(0,0,1000)` (placeholder-like, not realistic computed outputs).
  - `childrenCollapse` is consistently `false`.
  - `collapsibleStates` cycles through boolean triplets (e.g. `true,false,false` → ... → `false,false,false`).
  - `splitterSizes` sweeps many combinations of `{0,50,100,200,500}` and includes outlier oversized first values (`504, 554, ... 1382`) to stress boundary behavior.

### Dependencies
- Logical dependency on `IntList` (`QList<int>`) and historical `QTest` row-building style (`*t.newData(...)`).
- Semantic dependency on `QSplitter::setSizes` and collapsibility rules.
- Repository linkage: file is listed in test data (`CMakeLists.txt`) but active test loader (`setSizes_data()`) reads `setSizes3.dat`, not `extradata.txt`.

### Integration role
- Currently acts as archived/manual source material, not active runtime test input.
- Serves as a candidate corpus for future conversion into machine-readable rows (likely `setSizes3.dat` format).

### Risks / issues
- Data is effectively dead code due to `#if 0`.
- Placeholder `expectedSizes` means direct activation would not validate behavior meaningfully.
- Very large manual matrix is hard to audit; likely drift/staleness risk.
- Repeated/opaque row IDs (`ok##########`) reduce debuggability and may cause collisions if blindly migrated.

### Study notes
- Treat this chunk as a generated combinatorial test matrix draft, not trusted oracle output.
- If revived, conversion should be scripted: parse rows, recompute real expected sizes from current `QSplitter`, deduplicate names, and emit `setSizes3.dat` rows compatible with `setSizes_data()`.
- Keep this file only if needed as provenance; otherwise it is maintenance noise.
