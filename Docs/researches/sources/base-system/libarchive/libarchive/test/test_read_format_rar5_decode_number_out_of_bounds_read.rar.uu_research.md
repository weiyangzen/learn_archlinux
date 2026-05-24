# Research: sources/base-system/libarchive/libarchive/test/test_read_format_rar5_decode_number_out_of_bounds_read.rar.uu

Source group: `group-003661-16d58149515d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_arm.rar.uu`
- **Purpose:** UU-encoded RAR5 fixture targeting the ARM executable filter path.
- **Important config:** Encoded as `begin ... end` uuencode wrapper; payload is a binary `.rar`.
- **Dependencies / integration:** Consumed by a same-name RAR5 ARM filter test in the libarchive test harness.
- **Risks / study notes:** Large opaque payload; regression value is high but readability is low. If behavior changes, decode and inspect filter block metadata first.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_arm_filter_on_window_boundary.rar.uu`
- **Purpose:** Fixture for ARM filter behavior at/near dictionary window boundaries.
- **Important config:** Very small uuencoded payload, likely crafted to hit boundary arithmetic.
- **Dependencies / integration:** Used by an ARM-filter boundary regression test.
- **Risks / study notes:** Boundary cases are sensitive to off-by-one and mask-width bugs; good canary for circular-buffer math regressions.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_bad_filter.c`
- **Purpose:** Verifies unsupported RAR5 filter type yields `ARCHIVE_FAILED` (recoverable) rather than `ARCHIVE_FATAL`.
- **Important symbols/config:** `DEFINE_TEST(test_read_format_rar5_bad_filter)`, inline `data[]`, `archive_read_support_format_rar5`, `archive_read_open_memory`, checks for `"Unsupported filter type"`, then ensures next entry (`ok.txt`) still reads.
- **Dependencies / integration:** Depends on libarchive RAR5 decoder, error-state propagation, and test macros from `test.h`.
- **Risks / study notes:** Encodes precise bitstream assumptions; fragile to decoder refactors. Key invariant: per-entry decode failure must not abort archive traversal.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_bad_tables.c`
- **Purpose:** Ensures over-subscribed Huffman meta-table is rejected and data read fails.
- **Important symbols/config:** `extract_reference_file("test_read_format_rar5_bad_tables.rar")`, `archive_read_data_block` expected `ARCHIVE_FAILED`.
- **Dependencies / integration:** Uses generic support enablement (`archive_read_support_filter_all`, `archive_read_support_format_all`) and external fixture file.
- **Risks / study notes:** Protects `create_decode_tables()` correctness and safety; invalid Huffman tables are common fuzzing vectors.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_bad_tables.rar.uu`
- **Purpose:** Crafted invalid-table fixture for the bad-Huffman test above.
- **Important config:** UUencoded small RAR5 payload; intended to produce meta-table over-subscription.
- **Dependencies / integration:** Referenced by `test_read_format_rar5_bad_tables.c`.
- **Risks / study notes:** If test starts passing unexpectedly, check whether parser now tolerates malformed table incorrectly.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_bad_window_sz_in_mltarc_file.rar.uu`
- **Purpose:** Fixture for invalid window-size handling in multi-archive/solid context.
- **Important config:** RAR5 malformed window metadata encoded via uuencode.
- **Dependencies / integration:** Used by a corresponding regression/security test in suite history.
- **Risks / study notes:** Window-size misuse can cause OOB/corruption; keep this fixture stable across parser rewrites.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_blake2.rar.uu`
- **Purpose:** Fixture exercising RAR5 BLAKE2-related header/hash paths.
- **Important config:** RAR5 archive with integrity/hash metadata using BLAKE2 fields.
- **Dependencies / integration:** Consumed by a BLAKE2-specific RAR5 read test.
- **Risks / study notes:** Hash handling regressions can silently degrade verification behavior.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_block_hdr_fail_loop.c`
- **Purpose:** Regression test for infinite loop when compressed block-header parse returns `ARCHIVE_FAILED`.
- **Important symbols/config:** `DEFINE_TEST(test_read_format_rar5_block_hdr_fail_loop)`, tiny inline malformed `data[]`, nested header/data loops, final `archive_read_free` assertion.
- **Dependencies / integration:** Exercises `do_uncompress_file()` loop-exit logic in RAR5 reader.
- **Risks / study notes:** Critical liveness guard; prevents CPU spin hangs on malformed inputs.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_block_size_is_too_small.rar.uu`
- **Purpose:** Fixture for undersized compressed-block-size validation.
- **Important config:** Minimal crafted malformed block-size fields.
- **Dependencies / integration:** Referenced by a same-topic RAR5 parser test.
- **Risks / study notes:** Size checks are security-sensitive; this catches integer/length trust bugs.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_compressed.rar.uu`
- **Purpose:** Baseline valid compressed RAR5 fixture.
- **Important config:** General compressed entry behavior sample.
- **Dependencies / integration:** Used for positive-path decompression correctness.
- **Risks / study notes:** Good control fixture when debugging failures in malformed-case tests.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_data_ready_pointer_leak.rar.uu`
- **Purpose:** Fixture for `data_ready`/pointer-leak style regression.
- **Important config:** Filename and content indicate memory-state/pointer handling edge case.
- **Dependencies / integration:** Used by dedicated regression test for internal pointer lifecycle.
- **Risks / study notes:** Likely catches stale pointer reuse; high value for ASAN/UBSAN runs.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_decode_number_out_of_bounds_read.rar.uu`
- **Purpose:** Fixture targeting OOB-read risk in number-decoding logic.
- **Important config:** Crafted malformed bitstream for decode-number path.
- **Dependencies / integration:** Consumed by a decoder bounds-check regression test.
- **Risks / study notes:** Direct memory-safety coverage; keep in fuzz regression corpus.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_different_solid_window_size.rar.uu`
- **Purpose:** Exercises behavior when solid archives vary window size across entries/segments.
- **Important config:** Multi-part/solid semantics embedded in payload.
- **Dependencies / integration:** Used by solid-mode compatibility tests.
- **Risks / study notes:** Solid-state carryover bugs can corrupt subsequent entry decode.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_different_window_size.rar.uu`
- **Purpose:** Regression fixture for varying dictionary window sizes.
- **Important config:** Long crafted payload with repeated structures likely stressing reconfiguration.
- **Dependencies / integration:** Used by RAR5 window-resize tests.
- **Risks / study notes:** Potential integer-mask and state-reset pitfalls between files.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_different_winsize_on_merge.rar.uu`
- **Purpose:** Tests merge behavior when split/archive parts disagree on window size.
- **Important config:** Crafted metadata mismatch around merge/resume paths.
- **Dependencies / integration:** Consumed by split-volume merge tests.
- **Risks / study notes:** Merge-path mismatches can trigger decode corruption or unsafe state reuse.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_dirdata.rar.uu`
- **Purpose:** Fixture for directory-entry data/metadata handling in RAR5.
- **Important config:** Short archive focused on directory semantics.
- **Dependencies / integration:** Used by dir-entry parsing tests.
- **Risks / study notes:** Directory records should not be treated as regular file payload.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_distance_overflow.rar.uu`
- **Purpose:** Crafted case for LZ distance overflow/invalid back-reference handling.
- **Important config:** Malformed match-distance in compressed stream.
- **Dependencies / integration:** Decoder safety/regression test input.
- **Risks / study notes:** High memory-safety relevance (copy-from-history bounds).

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_encrypted.rar.uu`
- **Purpose:** Positive/negative-path fixture for encrypted RAR5 entries.
- **Important config:** RAR5 encryption headers and encrypted file bodies.
- **Dependencies / integration:** Used by password/encryption support tests.
- **Risks / study notes:** Error reporting and key-derivation path regressions are common.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_encrypted_filenames.rar.uu`
- **Purpose:** Fixture for encrypted header/filename handling.
- **Important config:** Filename metadata hidden/encrypted.
- **Dependencies / integration:** Test ensures header decryption behavior is correct.
- **Risks / study notes:** Header-crypto failures can appear as listing/parsing failures before data decode.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_extra_field_version.rar.uu`
- **Purpose:** Exercises extra-field version parsing in RAR5.
- **Important config:** Archive includes extra-field version data requiring strict parsing.
- **Dependencies / integration:** Used by extra-field compatibility tests.
- **Risks / study notes:** Versioned extra fields are forward-compatibility hot spots.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_fileattr.rar.uu`
- **Purpose:** Fixture for DOS/Windows-like file attribute mapping (readonly/hidden/system, etc.).
- **Important config:** Multiple entries named to reflect expected attributes.
- **Dependencies / integration:** Used by metadata/attribute interpretation tests.
- **Risks / study notes:** Cross-platform attribute mapping can silently regress.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_hardlink.rar.uu`
- **Purpose:** Validates hardlink representation in RAR5 extraction/listing.
- **Important config:** Contains a regular file and linked entry metadata.
- **Dependencies / integration:** Used by link semantics tests.
- **Risks / study notes:** Incorrect hardlink handling can duplicate data or lose link relationships.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_invalid_dict_reference.rar.uu`
- **Purpose:** Fixture for invalid dictionary/reference pointer during decompression.
- **Important config:** Malformed history-reference in compressed stream.
- **Dependencies / integration:** Used by decoder bounds-check tests.
- **Risks / study notes:** Directly targets invalid back-reference robustness.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_invalid_hash_valid_htime_exfld.rar.uu`
- **Purpose:** Mixed-validity fixture: invalid hash extra + valid high-resolution time extra.
- **Important config:** Header extras intentionally conflict in validity.
- **Dependencies / integration:** Exercises selective rejection/acceptance of extra fields.
- **Risks / study notes:** Ensures parser does not over-reject valid metadata when one extra is bad.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_leftshift1.rar.uu`
- **Purpose:** Regression fixture for left-shift/bit-manipulation edge case #1.
- **Important config:** Crafted bit patterns likely targeting UB/overflow paths.
- **Dependencies / integration:** Used by corresponding bitstream safety test.
- **Risks / study notes:** Compiler/arch-dependent UB risks; valuable for sanitizers.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_leftshift2.rar.uu`
- **Purpose:** Regression fixture for a second left-shift/bit arithmetic edge case.
- **Important config:** Small malformed payload with shift-sensitive decode inputs.
- **Dependencies / integration:** Companion to `leftshift1` coverage.
- **Risks / study notes:** Helps detect fixes that only handled one shift shape.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_loop_bug.c`
- **Purpose:** Ensures no infinite loop while reading data blocks from `test_read_format_rar5_loop_bug.rar`.
- **Important symbols/config:** `DEFINE_TEST(test_read_format_rar5_loop_bug)`, `archive_read_data_block` loop until non-`ARCHIVE_OK`, expects `archive_read_next_header` then `ARCHIVE_EOF`.
- **Dependencies / integration:** Uses external fixture and generic format/filter support enablement.
- **Risks / study notes:** Liveness regression guard similar to block-header-loop test, but via file-backed fixture path.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_loop_bug.rar.uu`
- **Purpose:** Fuzz-style reproducer fixture for historical loop bug.
- **Important config:** Very large uuencoded payload dominated by crafted bytes/zeros.
- **Dependencies / integration:** Referenced by `test_read_format_rar5_loop_bug.c`.
- **Risks / study notes:** Keep byte-exact; tiny mutations may remove the hang trigger.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_multiarchive.part01.rar.uu`
- **Purpose:** Part 1 of multi-volume RAR5 regression corpus.
- **Important config:** Split archive sequence (`part01`..`part05`), uuencoded.
- **Dependencies / integration:** Must be present with all sibling parts for merge/continuation tests.
- **Risks / study notes:** Missing/reordered parts produce misleading failures unrelated to parser correctness.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_multiarchive.part02.rar.uu`
- **Purpose:** Part 2 of multi-volume RAR5 fixture set.
- **Important config:** Continuation data for split-volume read path.
- **Dependencies / integration:** Coupled tightly to part01/03/04/05.
- **Risks / study notes:** Good for validating persistent decode state across volume boundaries.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_multiarchive.part03.rar.uu`
- **Purpose:** Part 3 of multi-volume RAR5 fixture set.
- **Important config:** Mid-sequence split archive payload.
- **Dependencies / integration:** Required for full test-chain reconstruction.
- **Risks / study notes:** Mid-part corruption can surface as later-part decode errors; diagnose with part index awareness.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_multiarchive.part04.rar.uu`
- **Purpose:** Part 4 of multi-volume RAR5 fixture set.
- **Important config:** Continuation volume with substantial compressed data.
- **Dependencies / integration:** Used in split-archive traversal and merge-state tests.
- **Risks / study notes:** Exercises long-running state carryover; useful for leak/liveness profiling.

### `sources/base-system/libarchive/libarchive/test/test_read_format_rar5_multiarchive.part05.rar.uu`
- **Purpose:** Final part of multi-volume RAR5 fixture set.
- **Important config:** Terminates split archive and final metadata/data segments.
- **Dependencies / integration:** Completes part01–part05 sequence for end-to-end multiarchive tests.
- **Risks / study notes:** End-of-sequence handling (final CRC/headers/end markers) is often where merge bugs surface.

