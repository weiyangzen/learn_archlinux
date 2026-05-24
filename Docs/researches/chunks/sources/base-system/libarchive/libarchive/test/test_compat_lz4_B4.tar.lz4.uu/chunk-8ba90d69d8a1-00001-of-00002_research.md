## CHUNK Research Notes — `sources/base-system/libarchive/libarchive/test/test_compat_lz4_B4.tar.lz4.uu` (bytes 0–262144)

### Purpose
This chunk is a **uuencoded binary fixture** (`begin 644 ...`) used by libarchive tests, not executable code.  
It represents a `.tar.lz4` sample compressed with LZ4 `-B4` settings, wrapped as `.uu` so it can be stored in source form.

### Important Symbols / Configuration
- No C symbols are defined in this file; it is test data.
- Filename convention encodes behavior under test:
  - `compat_lz4` = compatibility path for LZ4 decoding.
  - `B4` = LZ4 block-size option variant.
  - `.tar.lz4.uu` = tar archive compressed with lz4, then uuencoded.
- In `test_compat_lz4.c`, this fixture is consumed via:
  - `verify("test_compat_lz4_B4.tar.lz4.uu", n2);`
  - Expected entry names: `xfile`, `README`, `NEWS`.
  - Expected detected formats:
    - `archive_filter_code(...,0) == ARCHIVE_FILTER_LZ4`
    - `archive_format(...) == ARCHIVE_FORMAT_TAR_USTAR`

### Dependencies
- Test harness decodes/extracts fixture to a temporary file (`copy_reference_file(name)` path).
- Runtime dependency on LZ4 filter support in libarchive (`archive_read_support_filter_lz4`).
- General archive read stack:
  - `archive_read_support_filter_all`
  - `archive_read_support_format_all`
  - `archive_read_open_filename`
  - header iteration via `archive_read_next_header`

### Integration Role
- This fixture is one member of a matrix of LZ4 compatibility fixtures (`_B4`, `_B5`, `_B6`, `_B7`, `BD`, `BDBX`, etc.).
- Its role is to validate that libarchive can decode this specific block-size variant and still:
  - read entries in expected order,
  - correctly identify LZ4 filter and USTAR format,
  - reach clean `ARCHIVE_EOF`.

### Risks
- **Fixture corruption risk**: any byte change in uu payload can invalidate decode/archive expectations.
- **False diagnosis risk**: failures may appear in filter/format asserts but root cause can be uu decode or fixture transport corruption.
- **Platform feature variance**: if LZ4 support is partial, test may skip (`ARCHIVE_WARN` path), reducing coverage on some platforms.

### Study Notes
- Treat this chunk as immutable test vector data.
- When debugging failures, inspect in order:
  1. uu extraction path,
  2. LZ4 filter availability,
  3. archive entry sequence (`xfile`, `README`, `NEWS`),
  4. final filter/format assertions.
- For meaning of this fixture, `test_compat_lz4.c` is the authoritative behavior spec; the `.uu` payload itself is opaque by design.
