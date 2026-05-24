# Research: sources/base-system/libarchive/libarchive/test/test_read_format_gtar_sparse_1_13.tar.uu

Source group: `group-003655-44357a3af567`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_sparse_1_13.tar.uu`

- **Purpose:** Uuencoded tar fixture for legacy GNU tar sparse-format read tests; specifically one of the two “old GNU sparse format” archives validated by `test_read_format_gtar_sparse.c` (`verify_archive_file("..._1_13.tar", files)`).
- **Important symbols/configuration:**
  - Uu header: `begin 644 test_read_format_gtar_sparse_1_13.tar`.
  - Decoded tar has 3 entries: `sparse`, `sparse2`, `non-sparse`.
  - `sparse` and `sparse2` use tar typeflag `S` (GNU sparse old style).
  - Parsed sparse metadata:
    - `sparse`: stored size `1025`, real size `3145728`, 3 sparse map entries (header-only, no ext headers), map sum `1025`.
    - `sparse2`: stored size `50369`, real size `99000001`, `isextended=1`, 5 sparse extension headers, 99 map entries, map sum `50369`.
  - Key map shape for `sparse`: `999936+512`, `1999872+512`, `3145727+1` (last 1-byte tail marker).
- **Dependencies:** Consumed by libarchive test harness via `extract_reference_file`; relies on tar reader sparse handling (`archive_read_support_format_tar`) and block-wise read path (`archive_read_data_block`).
- **Integration role:** Regression corpus for parsing/streaming GNU sparse members across header + extension-map forms; provides large-hole files plus a nominal non-sparse entry in the same archive.
- **Risks:**
  - Binary fixture stored as uu text is hard to review; accidental corruption is not obvious in diffs.
  - `non-sparse` decodes as size `0`, while the test description/expected table suggests a 1-byte `'a'`; current test logic does not assert that all expected bytes were actually consumed, so this mismatch can be masked.
- **Study notes:**
  - Sparse map byte counts sum to physical stored payload (`size`), not logical file size (`realsize`).
  - Offsets are block-aligned before the expected `'a'` positions; tests implicitly verify zero-filled holes by scanning returned data blocks.

## FILE: `sources/base-system/libarchive/libarchive/test/test_read_format_gtar_sparse_1_17.tar.uu`

- **Purpose:** Companion uuencoded tar fixture for GNU tar 1.17 old sparse format; second baseline archive validated by `test_read_format_gtar_sparse.c` (`verify_archive_file("..._1_17.tar", files)`).
- **Important symbols/configuration:**
  - Uu header: `begin 644 test_read_format_gtar_sparse_1_17.tar`.
  - Decoded tar also has 3 entries: `sparse`, `sparse2`, `non-sparse`.
  - `sparse`/`sparse2` use typeflag `S`.
  - Parsed sparse metadata:
    - `sparse`: stored size `1024`, real size `3145728`, 3 map entries, no extension headers, map sum `1024`.
    - `sparse2`: stored size `50369`, real size `99000001`, `isextended=1`, 5 extension headers, 99 map entries, map sum `50369`.
  - Key map shape for `sparse`: `999936+512`, `1999872+512`, `3145728+0` (0-length terminal map entry).
- **Dependencies:** Same test-harness path and tar sparse parser dependencies as the 1.13 fixture.
- **Integration role:** Version-variant fixture to ensure libarchive handles subtle encoding differences between GNU tar releases while reconstructing identical logical sparse content expectations.
- **Risks:**
  - Very large uu payload has high maintenance cost and low human inspectability.
  - Same latent coverage gap around `non-sparse` effective content/size checking applies here.
- **Study notes:**
  - Compared to 1.13, logical contents are equivalent for tested sparse files, but sparse header encoding differs (`1024` vs `1025`, and terminal sparse map `+0` vs `+1`), making this a useful parser edge-case pair.
  - Only the `_posix10_modified` variant is in fuzz tar filesets; these two baseline fixtures are primarily deterministic regression inputs, not direct fuzz seeds in `test_fuzz_tar`.

