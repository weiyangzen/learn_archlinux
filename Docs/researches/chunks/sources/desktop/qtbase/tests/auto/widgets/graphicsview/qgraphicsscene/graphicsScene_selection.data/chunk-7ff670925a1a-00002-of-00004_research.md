## CHUNK Notes — `sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsscene/graphicsScene_selection.data` (bytes `262144-524288`)

### Purpose (inferred from context)
- This chunk is part of a large binary fixture (`~854 KB`) in the `qgraphicsscene` auto-test directory.
- It likely stores precomputed selection-related test vectors (geometry + expected item sets), but this cannot be proven from this chunk alone.
- Current `tst_qgraphicsscene.cpp` and `CMakeLists.txt` do not reference this file directly, so it appears to be legacy or currently unused test data in this checkout.

### Important symbols / data patterns seen in this chunk
- Strong repeated record-like structure with many 64-bit values matching IEEE-754-style constants, e.g.:
  - `0x3ff0000000000000` (`1.0`)
  - values with prefixes like `0x40..` / `0xc0..` (plausible positive/negative doubles).
- Repeated small integer tokens after numeric blocks, e.g. `0x00000001`, `0x00000002`, `0x00000003`, plus recurring IDs like `0x5b`, `0x75`, `0xd9`, `0x0c`.
- Overall shape suggests:
  - several floating-point fields per record (likely coordinates/rect/path parameters),
  - followed by a variable-length list/count of expected identifiers or flags.

### Dependencies
- File-format dependency is effectively on whatever historical reader produced/consumed this binary layout (likely Qt test code using stream/binary parsing in older revisions).
- In this repository state, no direct consumer was found under:
  - `tests/auto/widgets/graphicsview/qgraphicsscene/tst_qgraphicsscene.cpp`
  - `tests/auto/widgets/graphicsview/qgraphicsscene/CMakeLists.txt`

### Integration role
- Located beside `tst_qgraphicsscene.cpp` and other test assets, so it belongs to the Graphics View test corpus.
- Not included in current `TESTDATA` list in CMake and not referenced by code search, so it does not appear to affect current test execution here.

### Risks
- **Orphaned fixture risk:** stale binary may confuse maintainers if no active loader exists.
- **Opaque format risk:** without schema/reader, hard to validate correctness or regenerate.
- **Portability risk (if reactivated):** binary float/int layout may depend on stream version/endianness assumptions.

### Study notes / next verification steps
- If this fixture is expected to be active, recover provenance from Qt history (`git log --follow` on file and test).
- Locate historical parser/producer for this format before attempting edits.
- If confirmed unused, document deprecation or remove via cleanup patch to reduce repository noise.
