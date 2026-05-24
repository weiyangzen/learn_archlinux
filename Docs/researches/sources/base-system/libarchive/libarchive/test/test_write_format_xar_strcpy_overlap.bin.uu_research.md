# Research: sources/base-system/libarchive/libarchive/test/test_write_format_xar_strcpy_overlap.bin.uu

Source group: `group-003675-e1de8385c31a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/test/test_write_format_pax.c`
- **Purpose:** Round-trip test for PAX write/read behavior across normal files, sparse data, long pathnames, timestamps, and large uid/gid/uname/gname.
- **Key symbols/config:** `archive_write_set_format_pax()`, sparse map via `archive_entry_sparse_add_entry()`, long pathname beyond ustar limits, birthtime edge case (`birthtime > mtime` not stored).
- **Dependencies:** libarchive write/read APIs, `archive_entry_*`, test harness assertions from `test.h`.
- **Integration role:** Guards PAX metadata encoding/decoding compatibility and sparse reconstruction semantics.
- **Risks:** Relies on exact semantics (e.g., dropped birthtime) that could change; sparse test writes many zero blocks and assumes hole handling remains stable.
- **Study notes:** Good reference for “what PAX preserves vs normalizes,” especially sparse and timestamp handling.

### `sources/base-system/libarchive/libarchive/test/test_write_format_raw.c`
- **Purpose:** Validates RAW format constraints and round-trip for a single regular file.
- **Key symbols/config:** `test_format(int (*set_format)(struct archive *))`, expects second header to fail with `ARCHIVE_FATAL`, checks specific error strings.
- **Dependencies:** RAW writer/reader support, no filter, in-memory I/O.
- **Integration role:** Enforces RAW writer contract: one entry only, `AE_IFREG` only.
- **Risks:** String-literal error checks are brittle if wording changes.
- **Study notes:** Minimal canonical RAW behavior test.

### `sources/base-system/libarchive/libarchive/test/test_write_format_raw_b64.c`
- **Purpose:** Confirms RAW + Base64 filter output format.
- **Key symbols/config:** `archive_write_add_filter_b64encode()`, read as RAW/no filter and compare literal base64 envelope text.
- **Dependencies:** b64 filter path in writer.
- **Integration role:** Ensures filter layering produces expected encoded payload framing.
- **Risks:** Exact output text comparison can break on formatting tweaks.
- **Study notes:** Demonstrates RAW payload-as-text archive usage.

### `sources/base-system/libarchive/libarchive/test/test_write_format_shar_empty.c`
- **Purpose:** Verifies empty SHAR archive emits zero bytes.
- **Key symbols/config:** bytes-per-block and last-block forced to `1` to avoid padding noise.
- **Dependencies:** SHAR writer.
- **Integration role:** Confirms no synthetic header/footer for empty SHAR.
- **Risks:** None major; highly format-specific.
- **Study notes:** Simple padding-isolation pattern.

### `sources/base-system/libarchive/libarchive/test/test_write_format_tar.c`
- **Purpose:** Round-trip USTAR write/read over many odd block sizes.
- **Key symbols/config:** block-size loop; verifies used size rounds up to block multiple; mtime nsec truncation to 0 in ustar.
- **Dependencies:** ustar writer, generic read support.
- **Integration role:** Regression guard for block padding and core metadata in classic tar.
- **Risks:** Assumes exact 2048-byte minimal archive structure.
- **Study notes:** Good sample of block accounting expectations.

### `sources/base-system/libarchive/libarchive/test/test_write_format_tar_empty.c`
- **Purpose:** Checks empty USTAR and empty PAX tar outputs are exactly 1024 NUL bytes.
- **Key symbols/config:** fixed 512-byte block config; full-byte null scan.
- **Dependencies:** tar writers.
- **Integration role:** Validates end-of-archive marker generation.
- **Risks:** Strict size check tied to current tar termination policy.
- **Study notes:** Confirms both ustar/pax empty behavior parity.

### `sources/base-system/libarchive/libarchive/test/test_write_format_tar_sparse.c`
- **Purpose:** Validates sparse PAX writing/reading and partial-write behavior.
- **Key symbols/config:** `test_1()` full sparse payload; `test_2()` intentionally short data write; sparse regions `(0x10000,0x1000)` and `(0x80000,0x1000)`.
- **Dependencies:** PAX sparse support, archive entry sparse iteration.
- **Integration role:** Protects sparse map fidelity and zero-fill behavior when writer receives incomplete data.
- **Risks:** Large loops and exact size assumptions; sensitive to sparse encoding policy.
- **Study notes:** Strong reference for expected reconstruction semantics under under-write conditions.

### `sources/base-system/libarchive/libarchive/test/test_write_format_tar_ustar.c`
- **Purpose:** Byte-level validation of USTAR header encoding for mixed entry types and path length boundaries.
- **Key symbols/config:** `is_null()`, `myAssertEqualMem` macro (verify then zero), filename cases 99/100/256 chars with prefix split.
- **Dependencies:** USTAR writer internals, tar header field layout.
- **Integration role:** Deep format conformance test beyond round-trip.
- **Risks:** Extremely brittle to harmless writer normalization changes (checksums, field ordering nuances).
- **Study notes:** Excellent map of USTAR field offsets and expected octal encodings.

### `sources/base-system/libarchive/libarchive/test/test_write_format_tar_v7tar.c`
- **Purpose:** Byte-level conformance checks for legacy v7 tar writer.
- **Key symbols/config:** Similar to ustar test but v7 semantics; hardlink uses typeflag `1`; 100-char filename expected `ARCHIVE_FAILED`.
- **Dependencies:** v7 writer behavior.
- **Integration role:** Ensures legacy format constraints are enforced.
- **Risks:** Tight coupling to exact checksum/encoding details.
- **Study notes:** Useful contrast vs ustar feature limits.

### `sources/base-system/libarchive/libarchive/test/test_write_format_warc.c`
- **Purpose:** WARC write/read tests including multiple reader format-registration paths.
- **Key symbols/config:** `test_read()` helper; tests `archive_read_support_format_warc`, `*_by_code`, `archive_read_set_format`; multi-entry allowed; directories rejected (`ARCHIVE_FAILED`).
- **Dependencies:** WARC writer/reader.
- **Integration role:** Verifies baseline WARC interop and type constraints.
- **Risks:** Minimal direct payload checks beyond simple data.
- **Study notes:** Good for API usage variants.

### `sources/base-system/libarchive/libarchive/test/test_write_format_warc_empty.c`
- **Purpose:** Ensures invalid directory-like path entries are rejected and resulting archive is empty.
- **Key symbols/config:** rejects `"."`, `".."`, `"/"`, traversal variants; expects EOF on readback.
- **Dependencies:** WARC pathname validation path.
- **Integration role:** Security/sanitization regression guard.
- **Risks:** Behavior expectations depend on current path normalization policy.
- **Study notes:** Complements WARC positive-path tests with ignore/reject cases.

### `sources/base-system/libarchive/libarchive/test/test_write_format_xar.c`
- **Purpose:** Comprehensive XAR round-trip with metadata, xattrs, links, normalization, Unicode path, and option matrix.
- **Key symbols/config:** `test_xar(option)` reused across many `archive_write_set_options()` combinations (checksums/compression/levels); locale gate `en_US.UTF-8`.
- **Dependencies:** XAR support availability, locale, optional compression backends.
- **Integration role:** Broad behavioral regression suite for XAR writer/readback and option parser.
- **Risks:** Platform variance (unsupported options/locales) leads to skips; xattr order assumptions are explicit.
- **Study notes:** Key file for XAR capabilities and path canonicalization expectations.

### `sources/base-system/libarchive/libarchive/test/test_write_format_xar_bugs.c`
- **Purpose:** Replays fuzzer-generated binaries against XAR writer protocol to regression-test fixed bugs.
- **Key symbols/config:** `replay_xar_writer()`, `fuzz_consumer` helpers, randomized entry fields/options, two `DEFINE_TEST` cases bound to reference binaries.
- **Dependencies:** `test_fuzz_consumer.h`, extracted `.bin` references, XAR writer.
- **Integration role:** Hardens against prior memory-safety/logic bugs.
- **Risks:** Coverage limited to encoded corpus/protocol; no output validation besides “no crash/bad failure.”
- **Study notes:** Useful pattern for deterministic fuzz repro tests in unit harness.

### `sources/base-system/libarchive/libarchive/test/test_write_format_xar_empty.c`
- **Purpose:** Verifies empty XAR output remains zero bytes even when dot/traversal directory entries are submitted.
- **Key symbols/config:** entries like `"."`, `".."`, `"../"` return `ARCHIVE_OK` on header write but are effectively ignored.
- **Dependencies:** XAR writer availability.
- **Integration role:** Confirms XAR’s “ignore invalid logical roots” behavior rather than hard-fail.
- **Risks:** Semantics differ from WARC (which expects `ARCHIVE_FAILED`), easy area for cross-format confusion.
- **Study notes:** Important format-specific policy distinction.

### `sources/base-system/libarchive/libarchive/test/test_write_format_xar_strcpy_overlap.bin.uu`
- **Purpose:** UU-encoded binary corpus used by XAR bug replay test.
- **Key symbols/config:** `begin 644 ...` uu payload; decoded via `extract_reference_file()`.
- **Dependencies:** test harness reference extraction.
- **Integration role:** Repro input for overlap-related regression scenario.
- **Risks:** Opaque payload; meaning only via corresponding replay protocol.
- **Study notes:** Keep paired with `test_write_format_xar_bugs.c`.

### `sources/base-system/libarchive/libarchive/test/test_write_format_xar_underflow.bin.uu`
- **Purpose:** UU-encoded binary corpus for underflow-related XAR regression replay.
- **Key symbols/config:** same uu container pattern.
- **Dependencies:** reference extraction + fuzz replay harness.
- **Integration role:** Deterministic underflow regression input.
- **Risks:** Same as above (opaque, protocol-coupled).
- **Study notes:** Maintained as security regression artifact.

### `sources/base-system/libarchive/libarchive/test/test_write_format_zip.c`
- **Purpose:** Large ZIP round-trip suite across default/deflate/store modes, streaming vs seeking reads, Zip64 option, and encryption modes.
- **Key symbols/config:** `write_contents()`, `verify_contents(a, seeking, content)`, `zip:experimental`, optional zlib path, zipcrypt/aes128/aes256 passphrase flows.
- **Dependencies:** ZIP writer/reader, optional zlib/crypto support, test memory readers.
- **Integration role:** Core behavioral integration test for ZIP feature matrix.
- **Risks:** Some content assertions compare only 4 bytes for 5-byte writes in deflate/store subcases, reducing bug-detection strength.
- **Study notes:** Central “system test” for ZIP writer+reader interplay.

### `sources/base-system/libarchive/libarchive/test/test_write_format_zip64_stream.c`
- **Purpose:** Byte-for-byte verification of streaming ZIP64 archive layout.
- **Key symbols/config:** checks EOCD, Zip64 EOCD, locator, central/local headers, data descriptor with 64-bit sizes, extra fields (`ux`, `UT`, `xl`).
- **Dependencies:** ZIP writer internals; zlib affects compression method id.
- **Integration role:** Conformance guard for streaming Zip64 framing.
- **Risks:** Highly brittle to intentional metadata-format evolution.
- **Study notes:** Strong reference for expected ZIP64 binary structure.

### `sources/base-system/libarchive/libarchive/test/test_write_format_zip_compression_bzip2.c`
- **Purpose:** Validates ZIP+bzip2 compression mode and header/extra-field correctness.
- **Key symbols/config:** gated by `HAVE_BZLIB_H`; method id `12`; supports option-based compression-level path.
- **Dependencies:** bzip2 backend, ZIP experimental mode.
- **Integration role:** Ensures non-deflate compression integration works and remains readable.
- **Risks:** Timestamp-based assertions depend on localtime conversion consistency.
- **Study notes:** Template for compression-plugin-specific ZIP tests.

### `sources/base-system/libarchive/libarchive/test/test_write_format_zip_compression_lzmaxz.c`
- **Purpose:** Validates ZIP with LZMA-alone and XZ methods.
- **Key symbols/config:** `verify_xz_lzma(..., id, flags)`, method ids `14` (LZMA) and `95` (XZ), flags differ (`0xA` vs `0x8`), tests `threads=2`.
- **Dependencies:** `HAVE_LZMA_H`, ZIP experimental mode.
- **Integration role:** Guards advanced compression method encoding/decoding behavior.
- **Risks:** Header-level assertions may fail if flag policy changes while still compatible.
- **Study notes:** Good for method-ID/flag mapping.

### `sources/base-system/libarchive/libarchive/test/test_write_format_zip_compression_store.c`
- **Purpose:** Byte-level checks for uncompressed ZIP entries.
- **Key symbols/config:** tests both `zip:compression=store` and `zip:compression-level=0`, verifies data descriptor path and extras.
- **Dependencies:** ZIP writer core.
- **Integration role:** Baseline no-compression correctness and metadata stability.
- **Risks:** Strict offsets/fields; sensitive to any metadata extension changes.
- **Study notes:** Useful simplest ZIP binary layout reference.

### `sources/base-system/libarchive/libarchive/test/test_write_format_zip_compression_zstd.c`
- **Purpose:** Validates ZIP+Zstandard method behavior.
- **Key symbols/config:** gated by `HAVE_ZSTD_H`; method id `93`; tests compression-level and threads options.
- **Dependencies:** zstd backend.
- **Integration role:** Ensures newer ZIP compression method interoperability.
- **Risks:** Same timestamp/localtime brittleness as other byte-level ZIP tests.
- **Study notes:** Confirms zstd method wiring in writer + reader.

### `sources/base-system/libarchive/libarchive/test/test_write_format_zip_empty.c`
- **Purpose:** Verifies exact bytes of empty ZIP EOCD and readback across standard/test readers.
- **Key symbols/config:** expected 22-byte EOCD literal.
- **Dependencies:** ZIP read/write.
- **Integration role:** Guards empty-archive canonical output.
- **Risks:** Uses `archive_write_free(a)` on read objects (likely benign in harness, but suspicious API mismatch).
- **Study notes:** Minimal empty ZIP canonical reference.

### `sources/base-system/libarchive/libarchive/test/test_write_format_zip_empty_pathname.c`
- **Purpose:** Regression test for empty-pathname bug (OOB read caused by `&` vs `&&` short-circuit issue in `write_path()`).
- **Key symbols/config:** both regular and directory entries with `""` must return `ARCHIVE_FAILED`.
- **Dependencies:** ZIP writer pathname handling.
- **Integration role:** Security fix lock-in for empty pathname rejection.
- **Risks:** None major; focused regression.
- **Study notes:** Includes clear bug narrative in comments; useful for root-cause traceability.

### `sources/base-system/libarchive/libarchive/test/test_write_format_zip_empty_zip64.c`
- **Purpose:** Ensures forced Zip64 empty archive layout is correct.
- **Key symbols/config:** `archive_write_set_format_option(...,"zip64","1")`; expected 98-byte sequence with Zip64 EOCD + locator + classic EOCD.
- **Dependencies:** ZIP Zip64 writer path.
- **Integration role:** Validates Zip64 metadata generation even with zero entries.
- **Risks:** Exact byte checks are strict but intentional.
- **Study notes:** Good binary reference for empty Zip64 container.

### `sources/base-system/libarchive/libarchive/test/test_write_format_zip_entry_size_unset.c`
- **Purpose:** Tests ZIP behavior when file entry size is unset and Zip64 is explicitly disabled.
- **Key symbols/config:** checks length-at-end flag (`bit 3`), data descriptor, central/local header sizes/offsets.
- **Dependencies:** ZIP store mode, option parser (`zip:zip64=` disable).
- **Integration role:** Guards non-Zip64 fallback correctness for unknown-size stream writes.
- **Risks:** Manual offset arithmetic is error-prone if extras change.
- **Study notes:** Precise example of descriptor-driven ZIP writing.

### `sources/base-system/libarchive/libarchive/test/test_write_format_zip_file.c`
- **Purpose:** Byte-level verification of single-file ZIP archive format (non-Zip64).
- **Key symbols/config:** checks EOCD, central/local headers, extras (`ux`, `UT`, `xl`), descriptor sizes; compression method depends on zlib availability.
- **Dependencies:** ZIP writer + optional zlib.
- **Integration role:** Canonical single-entry format conformance test.
- **Risks:** Skips asserting exact compressed size directly in central header (commented), reducing strictness for that field.
- **Study notes:** Strong baseline ZIP structure walkthrough.

### `sources/base-system/libarchive/libarchive/test/test_write_format_zip_file_zip64.c`
- **Purpose:** Zip64 variant of single-file binary conformance test.
- **Key symbols/config:** requires `zip:zip64` + `zip:experimental`; validates Zip64 EOCD/locator and 64-bit descriptor sizes.
- **Dependencies:** ZIP Zip64 writer path.
- **Integration role:** Ensures forced Zip64 encoding remains standards-conformant.
- **Risks:** Similar brittleness to other byte-for-byte tests.
- **Study notes:** Compare side-by-side with non-Zip64 file test to learn deltas.

### `sources/base-system/libarchive/libarchive/test/test_write_format_zip_large.c`
- **Purpose:** Stress test for very large ZIP entries (>2GB, >4GB) without huge memory use.
- **Key symbols/config:** custom callback-backed pseudo-file store (`fileblocks`, gaps), `zip:compression=store`, `zip:fakecrc32`, size set includes 2GB/4GB boundaries and 5GB.
- **Dependencies:** callback I/O APIs, ZIP seekable and streamable readers.
- **Integration role:** Validates large-file writing, Zip64 necessity, and reader behavior under huge logical sizes.
- **Risks:** Complex custom read/seek simulation can hide bugs if callback logic is wrong; content not fully verified byte-for-byte for whole payload.
- **Study notes:** Important for understanding large-archive test strategy and Zip64 tail-record verification.

