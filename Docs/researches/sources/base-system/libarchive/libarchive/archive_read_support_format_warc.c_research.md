# Research: sources/base-system/libarchive/libarchive/archive_read_support_format_warc.c

Source group: `group-003633-7909ca569ad7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/libarchive/libarchive/archive_read_support_format_warc.c`

- **Purpose**
  - Implements libarchive read support for WARC records (`WARC/0.12` to `WARC/1.0`), exposing selected record bodies as archive entries.

- **Important symbols / config**
  - `archive_read_support_format_warc()` registers format callbacks.
  - Core callbacks: `_warc_bid`, `_warc_rdhdr`, `_warc_read`, `_warc_skip`, `_warc_cleanup`.
  - `struct warc_s` tracks content-length state (`cntlen/cntoff/unconsumed`), version cache, and string pool.
  - Record parsing helpers: `_warc_rdver`, `_warc_rdtyp`, `_warc_rduri`, `_warc_rdlen`, `_warc_rdrtm`, `_warc_rdmtm`.
  - Only `WARC-Type: resource` and `response` are materialized as files; others are skipped.

- **Dependencies**
  - libarchive read core (`__archive_read_ahead`, `__archive_read_consume`, entry setters).
  - Standard C time/ctype/string/stdlib.
  - Custom local helpers (`xmemmem`, `xstrpisotime`, `time_from_tm`) for strict header parsing.

- **Integration role**
  - Acts as a lightweight mapping layer from WARC headers to `archive_entry` metadata/path/size/times, while streaming raw record payload.

- **Risks**
  - Endpoint URIs ending with `/` are intentionally skipped (known TODO), so some web resources are dropped.
  - `_warc_skip()` assumes `\r\n\r\n` separator after content; malformed files can desync.
  - Custom `xmemmem()` uses XOR prefilter + partial compare path; correctness relies on follow-up conditions and is nontrivial to audit.

- **Study notes**
  - Read order is: bid by first line -> parse full header -> set `cntlen` -> stream body -> skip separator.
  - Good target for tests: URI normalization, unsupported types, malformed/missing mandatory headers, and time parsing edge cases.

---

## `sources/base-system/libarchive/libarchive/archive_read_support_format_xar.c`

- **Purpose**
  - Full XAR reader: parses XAR header + compressed XML TOC, builds file/xattr metadata model, then streams/decompresses file payloads.

- **Important symbols / config**
  - Build gating: if XML parser, zlib, and MD5/SHA1 support are missing, registration returns `ARCHIVE_WARN` (“not supported on this platform”).
  - Main state: `struct xar` (TOC offsets/checksums, decompression/checksum contexts, file heap, XML state machine).
  - Entry/xattr models: `struct xar_file`, `struct xattr`.
  - XML parser backends: libxml2, expat/bsdxml, or xmllite (Windows).
  - Compression enum: `NONE`, `GZIP`, `BZIP2`, `LZMA`, `XZ`.
  - Read pipeline: `read_toc()` -> `xar_read_header()` -> `xar_read_data()`.

- **Dependencies**
  - XML backend (one of libxml2/expat/bsdxml/xmllite).
  - zlib mandatory; bz2/lzma optional.
  - libarchive digest APIs for archived/extracted checksum verification.
  - libarchive charset conversion for UTF-8 TOC strings.

- **Integration role**
  - Converts TOC XML hierarchy into heap-ordered file entries, resolves hardlinks, applies attrs/xattrs/flags, and provides streaming decompressed content with checksum validation.

- **Risks**
  - Large, hand-maintained XML state machine (`enum xmlstatus` + `xml_start/xml_end/xml_data`) is fragile under spec drift.
  - Extensive optional-library branching increases platform-specific behavior differences.
  - `parse_time()` is strict-length but tolerant of some format variance (e.g., `Z` check disabled), so timestamp interpretation can differ from strict ISO expectations.
  - Unknown tags are tracked/skipped, which preserves compatibility but may silently ignore new semantics.

- **Study notes**
  - Start with `read_toc()` and `xml_*` callbacks to understand metadata population.
  - Then follow `rd_contents_init`/`rd_contents`/`decompress`/`checksum_*` for data plane behavior.
  - Hardlink resolution is post-TOC via `hdlink_list` + `hdlink_orgs`.

---

## `sources/base-system/libarchive/libarchive/archive_read_support_format_zip.c`

- **Purpose**
  - ZIP reader supporting both streaming and seekable modes, multiple compression methods, ZIP64, metadata extras, and encrypted entries (traditional + WinZip AES; strong encryption header parsing present but unsupported).

- **Important symbols / config**
  - Registration: `archive_read_support_format_zip()` calls both streamable and seekable registrations.
  - Central structures: `struct zip`, `struct zip_entry`.
  - Compression dispatch in `archive_read_format_zip_read_data()`:
    - Stored (0), Deflate (8), BZip2 (12), LZMA (14), Zstd (93), XZ (95), PPMd (98), AES marker (99 -> actual method in AES extra).
  - Extras parser `process_extra()` handles Zip64 (`0x0001`), timestamps (`0x5455`/`0x5855`), uid/gid fields, Unicode path (`0x7075`), AES (`0x9901`), etc.
  - Options: `compat-2x`, `hdrcharset`, `ignorecrc32`, `mac-ext`.
  - Seekable mode uses EOCD/Zip64 EOCD scanning + RB trees for local-header-order iteration and Mac resource-fork pairing.

- **Dependencies**
  - zlib, optionally bz2/lzma/zstd.
  - libarchive crypto/hmac/pbkdf2 abstractions for decryption.
  - libarchive red-black tree utilities, charset conversion, time conversion.

- **Integration role**
  - Primary ZIP backend in libarchive read path; chooses streaming-safe behavior when seek unavailable and richer central-directory behavior when seekable.

- **Risks**
  - Streaming unknown-length entries rely on signature scanning (`PK\007\010`), inherently ambiguous; code mitigates but still heuristic-sensitive.
  - Strong-encryption header is parsed then rejected as unsupported (intentional functional gap).
  - Many format branches (extras, compressions, encryption modes, Zip64 variants) create broad edge-case surface.
  - `ignorecrc32` option can mask corruption (intended for testing/perf scenarios).

- **Study notes**
  - Best reading path: local-header parse (`zip_read_local_file_header`) -> data dispatch -> EOF marker handling (`consume_end_of_file_marker`) -> CRC/size verification.
  - For seekable behavior, inspect `archive_read_format_zip_seekable_bid` + `slurp_central_directory` to understand offset correction and entry ordering.
  - Security-focused review should prioritize decryption init, passphrase retry loops, and descriptor/size consistency checks.

