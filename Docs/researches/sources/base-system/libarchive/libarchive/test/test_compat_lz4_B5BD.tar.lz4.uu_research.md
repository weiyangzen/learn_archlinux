# Research: sources/base-system/libarchive/libarchive/test/test_compat_lz4_B5BD.tar.lz4.uu

Source group: `group-003646-63694c2fcb5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/libarchive/libarchive/test/test_compat_lz4_B5BD.tar.lz4.uu`

- **Purpose**
  - UUencoded binary fixture for libarchive’s LZ4 compatibility test path.
  - Consumed by [`test_compat_lz4.c`](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/libarchive/test/test_compat_lz4.c:112) via `verify("test_compat_lz4_B5BD.tar.lz4.uu", n2)`.

- **Important symbols/configuration**
  - Intended variant label is `B5BD` (from filename and test comment).
  - `verify()` expects tar entry names `xfile`, `README`, `NEWS` (`n2` table).
  - Test asserts final detected filter/format is `lz4` + `ustar`.

- **Dependencies**
  - Test harness `copy_reference_file()` copies the `.uu` text unchanged, so runtime depends on filter auto-detection chain (`uu` decode + `lz4` + `tar`) via [`archive_read_support_filter_all()` call site](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/libarchive/test/test_compat_lz4.c:56).
  - Harness decode logic exists in [`extract_reference_file()`](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/test_utils/test_main.c:3158), but this test uses `copy_reference_file()`.

- **Integration role**
  - Exercises multi-filter ingest path from uuencoded fixture to final tar entries while explicitly requiring `archive_read_support_filter_lz4()` first.

- **Observed data points**
  - Decoded payload size: **103,812 bytes**.
  - LZ4 frame magic present: `04 22 4d 18`.
  - Frame descriptor bytes start with `FLG=0x64`, `BD=0x50`.

- **Risks**
  - The decoded stream is byte-identical to `test_compat_lz4_B5.tar.lz4.uu` in this repo (same SHA-256 and size), so this fixture may not currently provide extra coverage beyond `B5`.
  - Local environment lacked `lz4` CLI, so full out-of-band tar listing verification wasn’t performed outside the libarchive test harness.

- **Study notes**
  - Good candidate for fixture-audit: verify whether `B5BD` is intentionally duplicated or stale test data.

---

## FILE: `sources/base-system/libarchive/libarchive/test/test_compat_lz4_B6.tar.lz4.uu`

- **Purpose**
  - UUencoded LZ4 fixture for the `-B6` compatibility case in the same test group.
  - Referenced at [`verify("test_compat_lz4_B6.tar.lz4.uu", n2)`](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/libarchive/test/test_compat_lz4.c:106).

- **Important symbols/configuration**
  - Variant label `B6` (filename + test comment).
  - Shares expected logical archive content `xfile`, `README`, `NEWS` (`n2`).
  - Same verification path: header iteration, EOF check, filter/format assertions.

- **Dependencies**
  - Same chain dependency as above: `.uu` fixture copied as-is, then decoded/decompressed/parsed by libarchive read stack configured in `verify()`.

- **Integration role**
  - Provides a different LZ4 block-size variant within the B4/B5/B6/B7 matrix in `test_compat_lz4`.

- **Observed data points**
  - Decoded payload size: **53,696 bytes**.
  - LZ4 frame magic present: `04 22 4d 18`.
  - Frame descriptor bytes start with `FLG=0x64`, `BD=0x60`.
  - Smaller than B5 fixture, consistent with being a distinct compressed stream variant.

- **Risks**
  - Since this file and `B6BD` are byte-identical in-repo, part of the option-matrix may be redundant at fixture level.
  - Without external `lz4` tool in this environment, archive contents were not independently listed outside the unit test path.

- **Study notes**
  - Keep this fixture tied to matrix coverage, but consider adding a fixture-level uniqueness check in maintenance scripts to catch accidental duplicates.

