# Research: sources/base-system/libarchive/libarchive/test/test_read_format_gtar_sparse_1_17_posix01.tar.uu

Source group: `group-003656-8d03fd128bb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_sparse_1_17_posix00.tar.uu`

- **Purpose**: UU-encoded tar fixture used by libarchive tests to validate reading GNU tar sparse format 1.17 using the **POSIX.1-2000 PAX** style where sparse extents are represented as repeated per-extent keys.
- **Important symbols/configuration (from embedded text)**:
  - PAX-style keys: `GNU.sparse.size`, `GNU.sparse.numblocks`, many `GNU.sparse.offset`, `GNU.sparse.numbytes`.
  - Archive entries visibly include PAX header paths like `./PaxHeaders.*`, sparse payload names like `sparse` / `sparse2`, and a `non-sparse` file.
  - Very large sparse map (many repeated extent pairs), likely stress-testing high extent counts and metadata parsing limits.
- **Dependencies**:
  - Consumed by libarchive’s test harness plus sparse/PAX parsing code paths.
  - Depends on uuencode/uudecode-safe text transport (fixture integrity relies on exact bytes after decode).
- **Integration role**:
  - Part of the GNU sparse compatibility matrix for version 1.17.
  - Specifically exercises the parser path for PAX records that enumerate extents via repeated offset/length keys.
- **Risks**:
  - Opaque, generated artifact: hard to review manually, easy to corrupt via whitespace/line-ending edits.
  - Any truncation or wrap-width change in `.uu` breaks tar checksums/content silently until runtime tests fail.
- **Study notes**:
  - Treat as binary test data, not hand-edited source.
  - Best inspected by decoding and listing PAX headers/entries to correlate expected sparse extents with test assertions.

## `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_sparse_1_17_posix01.tar.uu`

- **Purpose**: UU-encoded tar fixture for GNU tar sparse format 1.17 **POSIX.1** variant using consolidated sparse mapping fields.
- **Important symbols/configuration (from embedded text)**:
  - PAX keys include `GNU.sparse.size`, `GNU.sparse.numblocks`, `GNU.sparse.name`, and especially `GNU.sparse.map=...` (comma-separated offset/length pairs).
  - Archive text shows `./PaxHeaders.*`, `./GNUSparseFile.*`, sparse payload names (`sparse`, `sparse2`), plus `non-sparse`.
  - Contains both short and very long sparse maps, indicating boundary/scale coverage.
- **Dependencies**:
  - Parsed by libarchive GNU-sparse + PAX handling logic under test.
  - Relies on unchanged uuencoded payload for deterministic regression behavior.
- **Integration role**:
  - Complements `posix00` by covering the alternate metadata encoding (`GNU.sparse.map`) in the same format generation.
  - Helps ensure compatibility across GNU tar sparse metadata conventions within 1.17 fixtures.
- **Risks**:
  - Same fixture fragility as above: tiny textual damage in `.uu` invalidates decoded tar.
  - Large inline map strings can mask malformed extents unless assertions explicitly validate ordering/size consistency.
- **Study notes**:
  - Compare with `posix00` to understand parser branches: repeated per-extent keys vs single map field.
  - Verify test expectations include both sparse reconstruction correctness and handling of adjacent non-sparse entries.

