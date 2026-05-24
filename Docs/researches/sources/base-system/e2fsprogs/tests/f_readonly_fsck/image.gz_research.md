# Research: sources/base-system/e2fsprogs/tests/f_readonly_fsck/image.gz

Source group: `group-001777-670ef5a8f630`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/e2fsprogs/tests/f_readonly_fsck/expect`
- **Purpose**: Golden output for this fsck regression test; defines exact expected stdout/stderr post-filtering.
- **Important signals**:
  - Shows full `e2fsck` pass sequence (Pass 1..5).
  - Contains a detected inconsistency (`Free blocks count wrong ...`) with `Fix? no`, matching read-only/no-modify mode.
  - Expects `Exit status is 0` and `crc did not change`, which are the core invariants.
- **Integration role**: Compared via `cmp` against generated log after `filter.sed`; any textual drift fails test.
- **Risks**:
  - Very strict text matching can break on harmless upstream message formatting changes.
  - Large numeric values (wraparound-looking counters) imply crafted corruption edge case; behavior may vary across e2fsprogs versions.
- **Study notes**: This test validates “detect issues but do not repair and do not mutate image” semantics, not “clean filesystem”.

### FILE: `sources/base-system/e2fsprogs/tests/f_readonly_fsck/image.gz`
- **Purpose**: Compressed filesystem image fixture used as fsck input.
- **Important symbols/config**: None in text form; binary payload only.
- **Dependencies**: Requires `gzip -d` and test harness temp-file handling.
- **Integration role**: Decompressed into `$TMPFILE`, then checked by fsck; CRC before/after confirms immutability.
- **Risks**:
  - Binary fixtures are opaque; provenance and intended corruption pattern are not self-documenting.
  - Fixture drift/recompression differences can invalidate CRC-based expectations.
- **Study notes**: Treat as canonical test corpus for readonly behavior; inspect with fs tools only if deeper corruption semantics are needed.

### FILE: `sources/base-system/e2fsprogs/tests/f_readonly_fsck/name`
- **Purpose**: Human-readable one-line test intent.
- **Content meaning**: “ensure that a readonly check doesn't modify the fs”.
- **Integration role**: Used by harness reporting to describe pass/fail output.
- **Risks**: Minimal; if description diverges from script behavior, test diagnostics become misleading.
- **Study notes**: Matches CRC-check logic in script exactly.

### FILE: `sources/base-system/e2fsprogs/tests/f_readonly_fsck/script`
- **Purpose**: End-to-end harness logic for readonly fsck regression.
- **Important symbols/configuration**:
  - `FSCK_OPT=-fn`: no-write / answer-no behavior.
  - `$TMPFILE`: temp image path.
  - `$CRCSUM`: checksum command used for before/after mutation detection.
  - `$FSCK ... -N test_filesys $TMPFILE`: runs checker against fixture.
  - `sed -f $cmd_dir/filter.sed`: normalizes output before compare.
- **Dependencies**: `dd`, `gzip/gunzip`, `fsck` wrapper (`$FSCK`), checksum tool, `sed`, `cmp`, `diff`, harness vars (`$test_name`, `$test_dir`, `$DIFF_OPTS`, etc.).
- **Integration role**:
  - Materializes image, runs fsck in readonly mode, appends exit status + CRC result, filters output, compares with expected file, emits `.ok` or `.failed`.
- **Risks / notable issues**:
  - `gunzip < $test_dir/expect.gz > $EXP1` appears inconsistent with `EXP=$test_name.tmp`; likely typo (`$EXP1` vs `$EXP`) and only masked when `expect.gz` is absent.
  - `dd ... count=512` before overwriting with decompressed image is likely defensive preallocation, but may be redundant.
  - Strict `cmp` against filtered log still sensitive to semantic output shifts.
- **Study notes**:
  - Core assertion is dual: fsck can report issues (`Fix? no`) while preserving byte-identical image (`crc did not change`).
  - Exit status expectation is explicitly encoded in the golden output, so behavior changes in status policy will fail test even if immutability holds.

