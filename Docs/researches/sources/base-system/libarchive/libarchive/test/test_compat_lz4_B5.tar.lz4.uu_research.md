# Research: sources/base-system/libarchive/libarchive/test/test_compat_lz4_B5.tar.lz4.uu

Source group: `group-003645-40e57f366ff9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/libarchive/libarchive/test/test_compat_lz4.c`

- **Purpose**
  - Regression test for libarchive’s LZ4 reader compatibility with `lz4 -d` behavior across multiple stream/layout variants.

- **Important symbols / configuration**
  - `verify(const char *name, const char *n[])`: common helper that opens fixture, enables LZ4 + all filters/formats, reads headers, checks expected entry names, verifies filter/format metadata.
  - `DEFINE_TEST(test_compat_lz4)`: drives many fixtures:
    - concatenated split streams
    - trailing non-LZ4 garbage
    - legacy stream
    - block size variants (`-B4`..`-B7`)
    - dependent blocks (`-BD`)
    - extra flag combination (`-BX`)
    - skippable frames case
  - Expected path lists:
    - `n`: `f1`, `f2`, `f3`, `d1/f1`, `d1/f2`, `d1/f3`
    - `n2`: `xfile`, `README`, `NEWS`

- **Dependencies**
  - libarchive read API (`archive_read_*`, `archive_filter_*`, `archive_format`).
  - test framework utilities from `test.h` (`assert*`, `copy_reference_file`, `skipping`).
  - fixture files `*.tar.lz4.uu`.

- **Integration role**
  - Validates LZ4 filter auto-detection and TAR decoding in the libarchive test suite; protects compatibility behavior at archive-reader boundary.

- **Risks / gaps**
  - In `verify()`, `if (r != ARCHIVE_OK)` inside the read loop uses stale `r` (from `archive_read_support_filter_lz4`) rather than latest read result; this branch is effectively non-functional as a per-entry error guard.
  - Platform-dependent skip (`ARCHIVE_WARN`) can hide regressions where LZ4 support is incomplete.

- **Study notes**
  - Focus on expected compatibility semantics: concatenation handling, stop-at-non-signature behavior, legacy frame support, skippable-frame tolerance.

---

## FILE: `sources/base-system/libarchive/libarchive/test/test_compat_lz4_1.tar.lz4.uu`

- **Purpose**
  - Uuencoded binary fixture for LZ4 compatibility testing; corresponds to “split then concatenated” LZ4 stream case.

- **Important symbols / configuration**
  - Uuencode header: `begin 644 test_compat_lz4_1.tar.lz4`.
  - Referenced by `verify("test_compat_lz4_1.tar.lz4.uu", n)`.

- **Dependencies**
  - Decoded/consumed by test harness via `copy_reference_file` + libarchive read path.

- **Integration role**
  - Confirms libarchive can read concatenated LZ4 streams and expose one coherent TAR entry sequence.

- **Risks**
  - Fixture integrity is opaque in-source (encoded text); accidental line-ending or encoding edits can silently break test meaning.

- **Study notes**
  - Decode with `uudecode`, inspect via `lz4 -d` and `tar -tf` when validating fixture provenance.

---

## FILE: `sources/base-system/libarchive/libarchive/test/test_compat_lz4_2.tar.lz4.uu`

- **Purpose**
  - Uuencoded fixture for “valid LZ4 stream + unrelated trailing data” behavior.

- **Important symbols / configuration**
  - Header: `begin 644 test_compat_lz4_2.tar.lz4`.
  - Used by `verify(..., n)`.
  - Encoded body visibly includes appended plaintext-like junk segment, matching test comment intent.

- **Dependencies**
  - Same fixture pipeline as other `.uu` samples.

- **Integration role**
  - Tests reader stop condition at end-of-stream when following bytes are not an LZ4 signature.

- **Risks**
  - High brittleness to small textual edits in uuencoded payload; failure mode may look like decompression error rather than semantic regression.

- **Study notes**
  - Useful fixture for distinguishing “stream end” vs “trailing garbage hard-fail” policy.

---

## FILE: `sources/base-system/libarchive/libarchive/test/test_compat_lz4_3.tar.lz4.uu`

- **Purpose**
  - Uuencoded fixture representing an LZ4 **legacy** stream.

- **Important symbols / configuration**
  - Header: `begin 644 test_compat_lz4_3.tar.lz4`.
  - Used by `verify(..., n)` for the same expected TAR paths as base sample set.

- **Dependencies**
  - Consumed by libarchive LZ4 filter in test harness.

- **Integration role**
  - Guards backward compatibility with legacy LZ4 framing, not only modern framed format.

- **Risks**
  - Legacy framing support is a common regression point when decoder internals are modernized.

- **Study notes**
  - Keep paired with non-legacy fixtures to detect accidental removal of legacy path handling.

---

## FILE: `sources/base-system/libarchive/libarchive/test/test_compat_lz4_B5.tar.lz4.uu`

- **Purpose**
  - Large uuencoded fixture for LZ4 block-size option `-B5` coverage.

- **Important symbols / configuration**
  - Header: `begin 644 test_compat_lz4_B5.tar.lz4`.
  - Mapped in test to expected names `xfile`, `README`, `NEWS` (`n2` set), indicating TAR payload differs from `n` fixtures.
  - Filename convention encodes compression parameter (`B5`).

- **Dependencies**
  - Same decode/read path; tied to `verify("..._B5...", n2)`.

- **Integration role**
  - Ensures decoder correctness across LZ4 block-size tuning variants; complements `B4/B6/B7`, `BD`, and `BX` matrix in the C test.

- **Risks**
  - Very large encoded artifact increases maintenance burden and review opacity.
  - Parameterized fixture families can drift (one file regenerated differently) without obvious textual cues.

- **Study notes**
  - If diagnosing failures, compare decoded metadata (`lz4 --list` if available) and TAR listing against sibling `B*` fixtures to isolate block-format vs payload issues.

