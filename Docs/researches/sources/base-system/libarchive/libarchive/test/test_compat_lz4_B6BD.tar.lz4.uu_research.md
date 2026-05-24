# Research: sources/base-system/libarchive/libarchive/test/test_compat_lz4_B6BD.tar.lz4.uu

Source group: `group-003647-d7928324a4c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/libarchive/libarchive/test/test_compat_lz4_B6BD.tar.lz4.uu`

- **Purpose**: Golden fixture for LZ4 compatibility tests, specifically the `-B6 -BD` variant (from how it is named and consumed in `test_compat_lz4.c`).
- **Important symbols/configuration**:
  - Uuencoded envelope (`begin 644 test_compat_lz4_B6BD.tar.lz4`).
  - Logical payload name indicates LZ4-compressed tar with block-size preset `B6` and block-dependency `BD`.
- **Dependencies**:
  - Test harness copies this file verbatim via `copy_reference_file(...)`.
  - Runtime decoding path depends on libarchive filter chain (`uu` + `lz4`) and tar format reader.
- **Integration role**:
  - Used by `verify("test_compat_lz4_B6BD.tar.lz4.uu", n2)` in `test_compat_lz4`.
  - Expected extracted entry names are `xfile`, `README`, `NEWS`.
- **Risks**:
  - Opaque binary fixture; regressions in uu/lz4 filter interaction can fail this case without obvious root cause from file contents alone.
  - Naming/fixture mismatch risk (if content no longer matches B6+BD semantics).
- **Study notes**:
  - This is data, not logic; behavioral meaning comes from `test_compat_lz4.c`.

---

## `sources/base-system/libarchive/libarchive/test/test_compat_lz4_B7.tar.lz4.uu`

- **Purpose**: Golden fixture for LZ4 `-B7` block-size compatibility path.
- **Important symbols/configuration**:
  - Uuencoded wrapper with decoded target `test_compat_lz4_B7.tar.lz4`.
  - Implied variant: `B7` (no `BD` suffix).
- **Dependencies**:
  - Same as other LZ4 uu fixtures: `copy_reference_file` + libarchive uu/lz4/tar support.
- **Integration role**:
  - Used by `verify("test_compat_lz4_B7.tar.lz4.uu", n2)`.
  - Validates that this framing/block-size variant still yields tar entries `xfile`, `README`, `NEWS`.
- **Risks**:
  - Coverage is name/path-based (entry names), not deep payload validation.
  - If LZ4 parser behavior changes around larger block presets, this fixture is the targeted regression check.
- **Study notes**:
  - Companion to `B4/B5/B6/B7` matrix in `test_compat_lz4.c`.

---

## `sources/base-system/libarchive/libarchive/test/test_compat_lz4_B7BD.tar.lz4.uu`

- **Purpose**: Golden fixture for LZ4 `-B7 -BD` compatibility path.
- **Important symbols/configuration**:
  - Uuencoded archive text; decoded name indicates `B7BD` variant.
- **Dependencies**:
  - libarchive uu filter + lz4 filter + tar format.
  - Test harness copy (not pre-decode).
- **Integration role**:
  - Used by `verify("test_compat_lz4_B7BD.tar.lz4.uu", n2)`.
  - Confirms block dependency mode works with larger block preset.
- **Risks**:
  - Similar to `B6BD`: opaque fixture, troubleshooting typically requires regenerating/decode tooling.
- **Study notes**:
  - Part of intentional compatibility matrix for LZ4 encoder options.

---

## `sources/base-system/libarchive/libarchive/test/test_compat_lzip.c`

- **Purpose**: Exercises libarchive read compatibility with lzip streams and edge cases.
- **Important symbols/configuration**:
  - `compat_lzip(...)`: validates two `.tlz` samples containing tar/ustar entries (`f1`, `f2`, `f3`, `d1/f1`, `d1/f2`, `d1/f3`).
  - `compat_lzip_3(...)`: reads RAW format from `test_compat_lzip_3.lz`, checks `data` entry and exact `65537`-byte read (boundary-focused).
  - `compat_lzip_4(...)`: validates `test_compat_lzip_4.tlz` contains `test.bin`.
  - Skip gate: if `archive_read_support_filter_lzip(...)` returns `ARCHIVE_WARN`, test is skipped.
  - Uses `extract_reference_file(...)` (uu decode to binary file before opening).
- **Dependencies**:
  - libarchive filter/format APIs (`archive_read_support_filter_lzip`, `archive_read_support_format_all/raw`, header/data APIs).
  - Test harness assertions and reference extraction helper.
  - Regeneration script tools in comment: `tar`, `split`, `lzip`, `uuencode`.
- **Integration role**:
  - Defines `DEFINE_TEST(test_compat_lzip)` entry point used by test runner.
  - Guards behavior parity with command-line `lzip` semantics:
    - concatenated streams should concatenate output,
    - trailing non-stream junk should be ignored/stopped at stream end.
- **Risks**:
  - Platform-dependent support can silently reduce coverage via skip.
  - Fixture generation script is shell-dependent and relies on external tools/versions.
  - Tar cases mostly validate entry ordering/names and format/filter IDs, not full content integrity.
- **Study notes**:
  - Commented script is the canonical provenance for `_1` and `_2` fixtures.
  - `65537` in `_3` is a deliberate off-64KiB boundary test.

---

## `sources/base-system/libarchive/libarchive/test/test_compat_lzip_1.tlz.uu`

- **Purpose**: Fixture for concatenated multi-stream lzip behavior (`test_compat_lzip_1.tlz`).
- **Important symbols/configuration**:
  - Uuencoded payload for `.tlz` file.
  - Generated (per comment script) by splitting tar into chunks, compressing each chunk separately, then concatenating compressed members.
- **Dependencies**:
  - Decoded by `extract_reference_file("test_compat_lzip_1.tlz")` in test harness.
  - Consumed by lzip filter + tar reader.
- **Integration role**:
  - Verifies libarchive mirrors lzip multi-member concatenation behavior.
- **Risks**:
  - If multi-member handling regresses, this fixture is primary signal.
- **Study notes**:
  - Expected tar member names are asserted in `compat_lzip(...)`.

---

## `sources/base-system/libarchive/libarchive/test/test_compat_lzip_2.tlz.uu`

- **Purpose**: Fixture for “valid lzip stream + trailing junk” compatibility behavior.
- **Important symbols/configuration**:
  - Uuencoded `.tlz` includes appended plain-text junk at EOF (visible in uu body as encoded text payload).
- **Dependencies**:
  - `extract_reference_file("test_compat_lzip_2.tlz")`, then lzip+tar read path.
- **Integration role**:
  - Ensures reader stops correctly at stream end and ignores unrelated trailing bytes.
- **Risks**:
  - EOF/junk handling regressions may surface here before other lzip fixtures.
- **Study notes**:
  - Generated directly by script block in `test_compat_lzip.c` (`echo ... >> file`).



