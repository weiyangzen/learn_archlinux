## CHUNK: `test_compat_lz4_B4BD.tar.lz4.uu` (partial view)

**Source file:** [test_compat_lz4_B4BD.tar.lz4.uu](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/libarchive/test/test_compat_lz4_B4BD.tar.lz4.uu)

- **Purpose**
  - This is a uuencoded test fixture (`begin 644 ...`) containing an LZ4-compressed tar sample used to validate libarchive’s LZ4 compatibility path.
  - It is one variant in a matrix of LZ4 samples with different compression flags.

- **Important symbols / configuration**
  - No C symbols/functions in this file; it is data-only.
  - Key metadata in this fixture: uuencode header naming `test_compat_lz4_B4BD.tar.lz4`.
  - Mapped test case comment states this sample was created with LZ4 `-B4` and `-BD` options (from [test_compat_lz4.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/libarchive/test/test_compat_lz4.c:109)).

- **Dependencies**
  - Consumed by `verify("test_compat_lz4_B4BD.tar.lz4.uu", n2)` in [test_compat_lz4.c](/home/sansha/Github/learn_archlinux/sources/base-system/libarchive/libarchive/test/test_compat_lz4.c:110).
  - Relies on test harness decode/copy flow (`copy_reference_file`) and runtime support for:
    - `archive_read_support_filter_lz4`
    - `archive_read_support_filter_all`
    - `archive_read_support_format_all`

- **Integration role**
  - Acts as a regression fixture in the LZ4 compatibility suite alongside `B4/B5/B6/B7`, `BD`, and `BDBX` variants.
  - Expected archive entry list for this subgroup is `{"xfile", "README", "NEWS"}` (`n2` in test).

- **Risks**
  - High fragility: newline/whitespace or encoding damage can silently break uudecode/decompression.
  - Large binary fixture size (~417 KB) increases repository/test payload.
  - If fixture generation tooling/options drift (LZ4 CLI behavior/version), test intent can become ambiguous unless regenerated consistently.

- **Study notes**
  - This chunk is only part of the fixture (first ~262 KB of ~417 KB), so integrity/contents cannot be fully confirmed from chunk alone.
  - Practical verification path: decode `.uu` -> decompress `.lz4` -> list tar entries; confirm it matches `n2` and still detects as `ARCHIVE_FILTER_LZ4` + `ARCHIVE_FORMAT_TAR_USTAR`.
