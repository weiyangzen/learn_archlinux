# Research: sources/base-system/e2fsprogs/tests/i_qcow/i_qcow.crc

Source group: `group-001828-7d3c4a589808`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/e2fsprogs/tests/i_qcow/i_qcow.crc`

### Purpose
Golden checksum manifest for the `i_qcow` test. It defines expected CRC values for three source images and each conversion stage:
- original decompressed image (`image`)
- raw output (`raw_image`)
- qcow2 output (`qcow_image`)
- qcow2 converted back to raw (`qcow_to_raw`)

### Important symbols / configuration
- Image cases: `image1024.orig`, `image2048.orig`, `image4096.orig`
- Per-case checksum keys are fixed and compared by name/order in the test script.

### Dependencies
- Consumed by the companion test script through `diff $CRC $CRC_TMP`.
- Implicitly tied to the checksum tool used by `$CRCSUM` in the test harness.

### Integration role
Acts as the expected-output oracle for regression detection in e2image raw/qcow2 conversion behavior.

### Risks
- Any legitimate format/output change in `e2image` will require checksum refresh or the test fails.
- Sensitivity to checksum algorithm/tool changes (if `$CRCSUM` behavior changes, baseline becomes invalid).

### Study notes
- `raw_image` and `qcow_to_raw` match in all three cases, which is the core round-trip property being verified.

---

## FILE: `sources/base-system/e2fsprogs/tests/i_qcow/script`

### Purpose
End-to-end regression test for `e2image` conversion paths:
1. decompress `.orig.bz2` fixture
2. convert image to raw (`-r`)
3. convert image to qcow2 (`-Q`)
4. convert qcow2 back to raw (`-r` on qcow2)
5. compute checksums and compare against `i_qcow.crc`

### Important symbols / configuration
- `test_description`: `"create/convert raw/qcow2 images"`
- `ORIG_IMAGES`: `image1024.orig image2048.orig image4096.orig`
- Output/temp artifacts per image via `mktemp` base:
  - `${IMAGE}.raw`
  - `${IMAGE}.qcow2`
  - `${IMAGE}.qcow2.raw`
- Key harness vars:
  - `$E2IMAGE_EXE` gate for skip/execute
  - `$E2IMAGE` executable path used for conversions
  - `$CRCSUM` checksum command
  - `$SRCDIR`, `$test_name` for locating fixtures/baseline
- Result signaling:
  - success: `touch $test_name.ok`
  - failure: symlink `$test_name.failed -> $test_name.log`
  - skip if tool missing

### Dependencies
- External tools: `bunzip2`, `mktemp`, `diff`, shell utilities.
- Test data: `$SRCDIR/$test_name/*.orig.bz2` and `$SRCDIR/$test_name/$test_name.crc`.
- Relies on e2fsprogs test harness conventions (`$test_name`, `.ok/.failed` markers).

### Integration role
This is a deterministic fixture-based compatibility test in the e2fsprogs test suite, validating that qcow2/raw conversion output remains stable and round-trip-consistent.

### Risks
- Strict checksum comparison can break on intended binary-output changes.
- If temp cleanup is interrupted, leftover files in `/tmp` may remain.
- Limited assertions: verifies byte-level outputs but not semantic filesystem integrity beyond conversion determinism.

### Study notes
- The script logs both command traces and computed checksums into `$test_name.log`, making failures diagnosable.
- Core invariant is explicit: `raw_image` checksum should equal `qcow_to_raw` checksum per fixture.

