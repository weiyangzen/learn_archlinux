# Research: sources/base-system/libarchive/libarchive/test/test_rar_multivolume_uncompressed_files.part02.rar.uu

Source group: `group-003651-e9c9eaf9d912`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `test_rar_multivolume_uncompressed_files.part02.rar.uu`
- **Purpose:** Uuencoded binary chunk of a multipart RAR fixture (`part02`) for multivolume/uncompressed RAR tests.
- **Important symbols/config:** `begin 644 ...part02.rar` uuencode header; payload is encoded bytes.
- **Dependencies:** Decoded by test harness utilities (e.g., reference-file extraction/uu decode path).
- **Integration role:** Supplies deterministic test input data for RAR reader behavior across volume boundaries.
- **Risks:** Truncation/corruption in any part will invalidate the whole reconstructed archive.
- **Study notes:** Excerpted decoded text appears to embed libarchive testing documentation HTML; treat as opaque fixture.

### `test_rar_multivolume_uncompressed_files.part03.rar.uu`
- **Purpose:** Multipart uuencoded fixture segment (`part03`) for the same RAR test corpus.
- **Important symbols/config:** Uuencode framing with `begin 644`.
- **Dependencies:** Requires ordered recombination with neighboring parts.
- **Integration role:** Continues the binary stream needed to reconstruct full multivolume archive content.
- **Risks:** Ordering mistakes or line damage cause decode/reassembly failure.
- **Study notes:** Contains mostly encoded data; not source logic.

### `test_rar_multivolume_uncompressed_files.part04.rar.uu`
- **Purpose:** Multipart RAR fixture segment (`part04`) in uuencoded form.
- **Important symbols/config:** Uuencoded payload plus filename metadata in header.
- **Dependencies:** Same decode/reassembly pipeline as other parts.
- **Integration role:** Middle segment of regression fixture for archive-reading tests.
- **Risks:** Any single-part mismatch can mask real parser regressions with fixture failures.
- **Study notes:** Keep checksums/versioning of fixture files stable.

### `test_rar_multivolume_uncompressed_files.part05.rar.uu`
- **Purpose:** Uuencoded `part05` of multivolume uncompressed RAR test data.
- **Important symbols/config:** Standard uu block markers.
- **Dependencies:** Must be extracted with the rest of the set.
- **Integration role:** Provides additional bytes used by RAR multivolume tests.
- **Risks:** Hidden corruption is hard to debug because fixture is encoded.
- **Study notes:** Prefer tooling to validate decoded output before test execution when debugging.

### `test_rar_multivolume_uncompressed_files.part06.rar.uu`
- **Purpose:** Uuencoded fixture segment (`part06`) for multipart RAR reference archive.
- **Important symbols/config:** Encoded binary; no executable code.
- **Dependencies:** Test harness decode + join sequence.
- **Integration role:** Supports reader tests for large/complex multivolume input.
- **Risks:** Decode path differences across platforms could affect fixture extraction.
- **Study notes:** Track fixture provenance to avoid accidental regeneration drift.

### `test_rar_multivolume_uncompressed_files.part07.rar.uu`
- **Purpose:** Segment `part07` of encoded RAR fixture set.
- **Important symbols/config:** Uu `begin/end` wrapping.
- **Dependencies:** Neighboring parts + extraction helper.
- **Integration role:** Continuation data for a single logical archive fixture.
- **Risks:** Partial checkout or missing files causes test false negatives.
- **Study notes:** Ensure CI includes all `.partNN.rar.uu` files.

### `test_rar_multivolume_uncompressed_files.part08.rar.uu`
- **Purpose:** Uuencoded segment `part08` of multivolume RAR fixture.
- **Important symbols/config:** Filename in header ties this to part index.
- **Dependencies:** Decoding utilities used in libarchive tests.
- **Integration role:** Fixture input for RAR parsing path.
- **Risks:** Difficult manual review due to encoding opacity.
- **Study notes:** Validate by round-trip decode/re-encode only when necessary.

### `test_rar_multivolume_uncompressed_files.part09.rar.uu`
- **Purpose:** Uuencoded `part09` data chunk for same RAR corpus.
- **Important symbols/config:** Standard uu line encoding.
- **Dependencies:** Requires full part chain.
- **Integration role:** Test-only artifact, not runtime library logic.
- **Risks:** Fixture-only failures can be mistaken for functional regressions.
- **Study notes:** When failures occur, first verify fixture reconstruction integrity.

### `test_rar_multivolume_uncompressed_files.part10.rar.uu`
- **Purpose:** Uuencoded `part10` segment; appears to include tail data and filesystem metadata encoded inside fixture.
- **Important symbols/config:** Uu header/footer; encoded payload includes archive entries/symlink-like names in decoded text snippets.
- **Dependencies:** Part reassembly with previous segments.
- **Integration role:** Final portion needed for complete multivolume test input.
- **Risks:** End-part corruption commonly manifests as EOF/CRC style failures.
- **Study notes:** This part likely carries archive tail structures; useful to inspect first when EOF logic regresses.

---

### `test_read_data_large.c`
- **Purpose:** Regression test for reading/writing a single large data block (10 MB) via libarchive.
- **Important symbols/config:**
  - Static buffers: `buff1` (archive memory), `buff2` (source data), `buff3` (readback).
  - `DEFINE_TEST(test_read_data_large)`.
  - Uses `archive_write_open_memory`, `archive_read_open_memory`, `archive_read_data`, `archive_read_data_into_fd`.
  - Windows compatibility macros for `open/close`.
- **Dependencies:** `test.h` helpers (`fill_with_pseudorandom_data`, assertions), libarchive read/write APIs, filesystem for temp file validation.
- **Integration role:** Verifies data path correctness for large single-call reads and `archive_read_data_into_fd` historical bugfix.
- **Risks:** Large static buffers increase memory footprint; assertion `tmpfilefd != 0` is slightly brittle (`0` can be valid fd in unusual contexts).
- **Study notes:** Good template for in-memory roundtrip tests and dual verification (memory compare + file descriptor sink).

### `test_read_disk.c`
- **Purpose:** Tests `archive_read_disk` user/group name lookup registration, cleanup callbacks, and standard lookup behavior.
- **Important symbols/config:**
  - Custom callbacks: `gname_lookup`, `gname_cleanup`, `uname_lookup`, `uname_cleanup`.
  - Sentinel magic values (`0x13579`, `0x1234`) validate callback state and cleanup execution.
  - Platform exceptions: `__CYGWIN__`, `__HAIKU__`.
  - `zero_groups[]` accepted names for gid 0 (`root`, `wheel`).
- **Dependencies:** `archive_read_disk_*lookup` APIs, platform passwd/group mapping.
- **Integration role:** Guards callback lifecycle semantics and fallback/default lookup behavior.
- **Risks:** Platform variability in gid/uid naming can produce fragile expectations; list must be maintained.
- **Study notes:** Demonstrates de-register/re-register flows and cleanup verification patterns.

### `test_read_disk_directory_traversals.c`
- **Purpose:** Comprehensive traversal behavior test suite for `archive_read_disk`, including recursion, symlink modes, atime restore, nodump, callbacks, wildcard/fullpath handling, and parent-directory edge cases.
- **Important symbols/config:**
  - Core helpers: `test_basic`, `test_symlink_hybrid`, `test_symlink_logical`, `test_symlink_logical_loop`, `test_restore_atime`, `test_callbacks`, `test_nodump`, `test_parent`.
  - Atime probe: `atimeIsUpdated()`.
  - Metadata filter callback: `metadata_filter`.
  - Behavior flags: `ARCHIVE_READDISK_RESTORE_ATIME`, `ARCHIVE_READDISK_HONOR_NODUMP`.
  - Windows-specific paths/wildcards (`archive_read_disk_open_w`, `//?/` prefix).
  - Environment gates: `SKIP_TEST_RESTORE_ATIME`, `IGNORE_TRAVERSALS_TEST4`.
- **Dependencies:** Extensive test harness filesystem helpers (`assertMakeDir`, `assertMakeSymlink`, `assertUtimes`, etc.), platform syscall behavior.
- **Integration role:** High-value integration coverage for directory walker correctness and safety semantics.
- **Risks:** Heavily platform-dependent timing/metadata behavior; potential flakiness from filesystem mount options, symlink permissions, nodump support.
- **Study notes:** Central reference for expected `archive_read_disk` traversal semantics and cross-platform conditionals.

### `test_read_disk_entry_from_file.c`
- **Purpose:** Validates `archive_read_disk_entry_from_file` metadata population and custom uname/gname lookup integration.
- **Important symbols/config:**
  - Lookup callbacks always return `"FOO"` / `"FOOGROUP"`.
  - Creates a local file `foo` with 4 bytes.
  - Calls `archive_read_disk_entry_from_file(a, entry, -1, NULL)`.
- **Dependencies:** `archive_read_disk_new`, lookup registration APIs, archive entry object APIs.
- **Integration role:** Confirms single-entry metadata enrichment path independent of full traversal.
- **Risks:** Minimal; relies on local write permission.
- **Study notes:** Useful minimal pattern for testing direct stat-to-entry mapping.

### `test_read_extract.c`
- **Purpose:** End-to-end extraction test from an in-memory ustar archive with mixed entry types and permission modes.
- **Important symbols/config:**
  - `BUFF_SIZE`, `FILE_BUFF_SIZE`.
  - Creates entries: dirs, regular files, implicit parent dirs, normalized paths (`a/../b/...`), optional symlink.
  - Uses `assertUmask(022)`.
  - First extraction uses `ARCHIVE_EXTRACT_PERM`; others use default flags.
- **Dependencies:** libarchive write+read APIs, harness random data helper, filesystem assertions.
- **Integration role:** Validates archive extraction semantics, permission handling, umask interaction, directory creation, and symlink restoration.
- **Risks:** Mode checks can vary with sgid inheritance nuances (test already accounts for some).
- **Study notes:** Good map of expected differences with/without `ARCHIVE_EXTRACT_PERM`.

### `test_read_file_nonexistent.c`
- **Purpose:** Verifies fatal error path for opening a nonexistent archive filename.
- **Important symbols/config:** Expects `ARCHIVE_FATAL` from `archive_read_open_filename(... "notexistent.tar" ...)`.
- **Dependencies:** Basic read API + format support registration.
- **Integration role:** Negative-path sanity check for open failure behavior.
- **Risks:** Very low.
- **Study notes:** Minimal failure test scaffold.

### `test_read_files_compressed.c`
- **Purpose:** Regression for opening a sequence of compressed-part files via `archive_read_open_filenames`.
- **Important symbols/config:**
  - `reffiles[] = {"...part01", "...part02", NULL}`.
  - Expects immediate `ARCHIVE_EOF` on next header.
- **Dependencies:** `extract_reference_files`, multi-file open API, filter/format support-all.
- **Integration role:** Ensures file-list input handling and compressed stream behavior across multiple source files.
- **Risks:** Fixture bytes are tiny/synthetic; behavior may be subtle around empty streams.
- **Study notes:** Pairs with tiny `.uu` fixtures below.

### `test_read_files_compressed.part01.uu`
- **Purpose:** Tiny uuencoded fixture (`part01`) consumed by `test_read_files_compressed`.
- **Important symbols/config:** `begin 644` uu wrapper; very short payload.
- **Dependencies:** Extraction/uu decode helper.
- **Integration role:** First segment of synthetic multi-file compressed input.
- **Risks:** Any byte change alters expected EOF behavior.
- **Study notes:** Keep alongside `part02` as an atomic pair.

### `test_read_files_compressed.part02.uu`
- **Purpose:** Tiny uuencoded fixture (`part02`) companion to `part01`.
- **Important symbols/config:** Uu wrapper and minimal payload.
- **Dependencies:** Same decode path.
- **Integration role:** Completes test input for multi-filename compressed read.
- **Risks:** Missing second part changes stream interpretation.
- **Study notes:** Designed for boundary/concatenation handling rather than content extraction.

### `test_read_filter_compress.c`
- **Purpose:** Negative/edge tests for legacy Unix `compress` (`.Z`) filter parsing.
- **Important symbols/config:**
  - `test_read_filter_compress_truncated`: 2-byte truncated header expects `ARCHIVE_FATAL`.
  - `test_read_filter_compress_empty2`: minimal valid empty stream expects `ARCHIVE_EOF`, filter code/name checks, empty format.
  - `test_read_filter_compress_invalid`: invalid flags byte expects `ARCHIVE_FATAL`.
- **Dependencies:** `archive_read_support_filter_compress`, format support-all.
- **Integration role:** Hardens header parsing and format detection for malformed/short input.
- **Risks:** Low; purely memory-backed deterministic cases.
- **Study notes:** Useful examples for constructing binary-minimal filter tests.

### `test_read_filter_grzip.c`
- **Purpose:** Validates reading a `.tar.grz` archive through grzip filter.
- **Important symbols/config:**
  - Gate: `canGrzip()`.
  - Expects `ARCHIVE_WARN` on filter support registration (external helper scenario).
  - Verifies ordered entry list and final filter/format metadata.
- **Dependencies:** External `grzip` availability when builtin support absent, reference fixture extraction.
- **Integration role:** Ensures grzip integration works and reports correct filter identity.
- **Risks:** External-tool dependency introduces environment variability.
- **Study notes:** Entry order includes directory-content paths only (no separate dir entries in expected list here).

### `test_read_filter_grzip.tar.grz.uu`
- **Purpose:** Uuencoded binary reference archive for grzip filter test.
- **Important symbols/config:** Encoded `.tar.grz` fixture bytes.
- **Dependencies:** `extract_reference_file` decoding path.
- **Integration role:** Input corpus for `test_read_filter_grzip`.
- **Risks:** Fixture corruption misdiagnosed as decoder regression.
- **Study notes:** Opaque test artifact.

### `test_read_filter_gzip_recursive.c`
- **Purpose:** Security/regression test for recursive/nested gzip behavior that should fail safely.
- **Important symbols/config:**
  - Gate: `archive_zlib_version() != NULL`.
  - Opens crafted `.gz` and expects `ARCHIVE_FATAL`.
  - Verifies top-level filter detected as gzip.
- **Dependencies:** zlib and reference fixture.
- **Integration role:** Protects against pathological nested gzip metadata expansion.
- **Risks:** If sanity limits regress, could trigger high memory pressure.
- **Study notes:** Complements OSS-Fuzz testcase fixture below.

### `test_read_filter_gzip_recursive.gz.uu`
- **Purpose:** Uuencoded crafted gzip payload from OSS-Fuzz for recursive header expansion stress.
- **Important symbols/config:** Includes plain-text provenance and bug context before uu block.
- **Dependencies:** Reference extraction + gzip filter path.
- **Integration role:** Reproduces a known pathological case (huge nested filename/comment growth).
- **Risks:** If safeguards fail, potential memory/time blowup.
- **Study notes:** Security-relevant regression artifact; preserve exactly.

### `test_read_filter_lrzip.c`
- **Purpose:** Validates `.tar.lrz` reading through lrzip filter and expected entry ordering.
- **Important symbols/config:**
  - Gate: `canLrzip()`.
  - Expects `ARCHIVE_WARN` at support registration (external decode path possible).
  - Checks filter code/name and `ARCHIVE_FORMAT_TAR_GNUTAR`.
- **Dependencies:** lrzip command-line availability in some configurations; fixture extraction.
- **Integration role:** Ensures lrzip decoding interoperability and metadata reporting.
- **Risks:** External tool behavior/version drift.
- **Study notes:** Expected list includes explicit directory entry (`d1/`).

### `test_read_filter_lrzip.tar.lrz.uu`
- **Purpose:** Uuencoded lrzip-compressed tar fixture used by lrzip test.
- **Important symbols/config:** Binary `.tar.lrz` payload.
- **Dependencies:** decode helper and test file extraction.
- **Integration role:** Deterministic input for `test_read_filter_lrzip`.
- **Risks:** Any encoding-line edits invalidate stream.
- **Study notes:** Keep as immutable fixture data.

### `test_read_filter_lzop.c`
- **Purpose:** Validates lzop filter read path and fallback behavior when support is unavailable.
- **Important symbols/config:**
  - Gate/decision logic around `archive_read_support_filter_lzop` return (`OK`, `WARN`, or unsupported).
  - Uses `canLzop()` to decide skip vs failure.
  - Verifies entry names, filter stack count (`2`), filter code/name, and ustar format.
- **Dependencies:** Builtin lzop support or external `lzop`; reference fixture.
- **Integration role:** Cross-platform lzop compatibility and filter identification test.
- **Risks:** Mixed internal/external decode paths can differ across environments.
- **Study notes:** Strong example of robust skip/fallback handling around optional compressors.

### `test_read_filter_lzop.tar.lzo.uu`
- **Purpose:** Uuencoded `.tar.lzo` fixture for lzop filter tests.
- **Important symbols/config:** Encoded binary with mode `664`.
- **Dependencies:** extraction helper + lzop decoder path.
- **Integration role:** Input corpus for `test_read_filter_lzop` (and related lzop behavior checks).
- **Risks:** Fixture drift could break expected ordering/metadata assertions.
- **Study notes:** Store and review as binary fixture, not human-edited text.

