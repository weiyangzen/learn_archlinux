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
