# Research: sources/base-system/libarchive/libarchive/archive_read_support_filter_program.c

Source group: `group-003629-e9e9871ed83e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/archive_read_support_filter_program.c`
- **Purpose:** Adds a generic read filter that runs an external program and streams transformed output into libarchive.
- **Important symbols/configuration:** `archive_read_support_filter_program(_signature)`, `program_bidder`, `program_filter`, `program_bidder_bid`, `__archive_read_program`, `child_read`, `child_stop`; one-time `INT_MAX` bid when no signature (`inhibit` guard).
- **Dependencies:** Core read-filter APIs (`archive_read_private.h`), process helpers from `filter_fork.h` (`__archive_create_child`, `__archive_check_child`), POSIX process/pipe syscalls.
- **Integration role:** Used both for user-specified program filters and as fallback path in other filters when native libs are unavailable.
- **Risks:** External command execution surface; pipe backpressure/deadlock sensitivity; platform-specific Windows polling workaround may impact performance; subtle child-exit handling paths.
- **Study notes:** Track lifecycle: register bidder -> bid/init -> child I/O pump (`child_read`) -> sticky child reap/status (`child_stop`) -> close cleanup.

### `sources/base-system/libarchive/libarchive/archive_read_support_filter_rpm.c`
- **Purpose:** Strips RPM container metadata (lead/header/padding) and exposes the embedded archive stream.
- **Important symbols/configuration:** `struct rpm` state machine (`ST_LEAD`, `ST_HEADER`, `ST_HEADER_DATA`, `ST_PADDING`, `ST_ARCHIVE`), `rpm_bidder_bid`, `rpm_filter_read`, `RPM_LEAD_SIZE`, `RPM_MIN_HEAD_SIZE`.
- **Dependencies:** `archive_endian.h` for big-endian header fields; upstream filter lookahead/consume APIs.
- **Integration role:** Acts as pre-filter so normal archive format readers consume the inner payload (typically cpio-like content).
- **Risks:** Header length math depends on untrusted fields (`section`, `bytes`); malformed streams can force repeated state transitions and error paths.
- **Study notes:** Best read as a streaming parser that skips structured prefixes until first non-header block, then switches to pass-through.

### `sources/base-system/libarchive/libarchive/archive_read_support_filter_uu.c`
- **Purpose:** Detects and decodes uuencoded or `begin-base64` encoded data into binary stream data.
- **Important symbols/configuration:** `struct uudecode` state machine (`ST_FIND_HEAD`, `ST_READ_UU`, `ST_UUEND`, `ST_READ_BASE64`, `ST_IGNORE`), lookup tables (`ascii`, `uuchar`, `base64`, `base64num`), `UUENCODE_BID_MAX_READ`, `UUENCODE_MAX_LINE_LENGTH`.
- **Dependencies:** Archive read-filter framework plus `archive_entry` metadata APIs (`mode`, pathname from uu header).
- **Integration role:** Lets libarchive consume archives embedded in text transports (mail/news style uu/base64 wrappers).
- **Risks:** Complex line/buffer boundary logic; long-line handling and dynamic buffer growth are failure-prone areas; malformed input can flip to hard fatal errors quickly.
- **Study notes:** Follow two phases separately: bid-time textual validation (`bid_get_line`) and decode-time per-line state transitions.

### `sources/base-system/libarchive/libarchive/archive_read_support_filter_xz.c`
- **Purpose:** Supports xz, raw lzma, and lzip filters with native liblzma path or external-program fallback.
- **Important symbols/configuration:** bidders `xz_bidder_bid`, `lzma_bidder_bid`, `lzip_bidder_bid`; `private_data`; shared init/read via `xz_lzma_bidder_init` and `xz_filter_read`; lzip-specific `lzip_init`/`lzip_tail`; `LZMA_MEMLIMIT`.
- **Dependencies:** Optional `liblzma` (`HAVE_LZMA_H && HAVE_LIBLZMA`), else `__archive_read_program` fallback commands.
- **Integration role:** Core compression layer used before format decoders; lzip path additionally validates member CRC/size trailers.
- **Risks:** LZMA signature is intentionally weak (false-positive risk noted in comments); large memlimit can enable heavy resource use; fallback shell command path inherits external-tool/runtime risks.
- **Study notes:** Separate mental models: detection quality (bid) vs decode correctness (liblzma state machine + lzip trailer checks).

### `sources/base-system/libarchive/libarchive/archive_read_support_filter_zstd.c`
- **Purpose:** Detects and decompresses zstd streams, including leading skippable frames.
- **Important symbols/configuration:** `zstd_bidder_bid` scans skippable frame chain (up to `max_lookahead` 64 KiB), `private_data` with `ZSTD_DStream`, `zstd_filter_read`, fallback init via `__archive_read_program("zstd -d -qq")`.
- **Dependencies:** Optional `libzstd`; endian helpers for magic/frame-size parsing.
- **Integration role:** Compression filter stage that yields plain bytes to downstream format readers.
- **Risks:** Detection can fail for extreme skippable-prefix sizes beyond lookahead bound; truncated in-frame EOF is fatal; external fallback depends on tool availability and process behavior.
- **Study notes:** The `in_frame` flag is key: it distinguishes clean stream end from truncated frame end.

### `sources/base-system/libarchive/libarchive/archive_read_support_format_7zip.c`
- **Purpose:** Full 7z format reader: bidding, header parsing (including encoded headers), entry metadata mapping, and multi-codec data extraction.
- **Important symbols/configuration:** large `_7zip` state object; codec IDs (`_7Z_LZMA`, `_7Z_BZ2`, `_7Z_DEFLATE`, `_7Z_ZSTD`, crypto IDs, BCJ/BCJ2 IDs); property IDs (`kHeader`, `kFilesInfo`, etc.); limits (`UMAX_ENTRY`, SFX scan bounds); pipeline functions `slurp_central_directory`, `read_Header`, `setup_decode_folder`, `init_decompression`, `decompress`, `read_stream`.
- **Dependencies:** Optional `liblzma`, `bzlib`, `zlib`, `zstd`, PPMd internals, endian/time helpers, archive entry conversion APIs.
- **Integration role:** One of the most complex format backends; bridges parsed 7z metadata/folders to generic `archive_read_next_header` / `archive_read_data` behavior.
- **Risks:** High complexity and many state transitions; malformed archives can target boundary arithmetic and allocation paths; partial codec/filter-combination support; encrypted codecs explicitly unsupported (detected and failed); BCJ2 path has significant memory/state coupling.
- **Study notes:** Trace control flow in order: bid/data offset (incl SFX) -> central directory/header decode -> folder decoder setup -> per-entry stream reads/CRC checks.

### `sources/base-system/libarchive/libarchive/archive_read_support_format_all.c`
- **Purpose:** Convenience API to register all archive format readers.
- **Important symbols/configuration:** `archive_read_support_format_all`; explicit cheap-first and expensive-last registration order; clears warnings and returns `ARCHIVE_OK`.
- **Dependencies:** Relies on each per-format registration function.
- **Integration role:** Standard “enable everything” entrypoint for consumers that prefer broad compatibility over precise capability handling.
- **Risks:** Suppresses warnings from partial backend availability, so callers may miss degraded support unless enabling formats individually.
- **Study notes:** Ordering comments explain bid-performance strategy; useful when tuning startup/read-ahead costs.

### `sources/base-system/libarchive/libarchive/archive_read_support_format_ar.c`
- **Purpose:** Reader for `ar` archives with GNU/SVR4 and BSD variant handling.
- **Important symbols/configuration:** `struct ar` tracking remaining/unconsumed bytes, padding, GNU string table; `_ar_read_header` variant inference; GNU `//` name table and `/NNN` indirection; BSD `#1/len` long-name embedding; numeric parsers `ar_atol8`/`ar_atol10`.
- **Dependencies:** `archive_entry` metadata setters, read-ahead/consume APIs.
- **Integration role:** Format backend for static-library style archives, symbol-table entries, and mixed variant headers.
- **Risks:** Variant detection is heuristic (commented ambiguity around exact-length names); string-table robustness depends on strict table parsing; malformed padding/size causes truncation fatals.
- **Study notes:** Keep `entry_bytes_remaining` and `entry_bytes_unconsumed` invariants in sync when analyzing data/skip paths.

### `sources/base-system/libarchive/libarchive/archive_read_support_format_by_code.c`
- **Purpose:** Enables a single format backend based on `format_code`.
- **Important symbols/configuration:** `archive_read_support_format_by_code` switch on `format_code & ARCHIVE_FORMAT_BASE_MASK`.
- **Dependencies:** All per-format `archive_read_support_format_*` entrypoints.
- **Integration role:** Targeted alternative to “enable all”; useful for strict format whitelists and clearer error semantics.
- **Risks:** Unknown/new format codes return programmer error (`ARCHIVE_FATAL`), so callers must keep code mapping current.
- **Study notes:** This file is effectively dispatch glue; behavior quality depends on downstream format-specific registration.

