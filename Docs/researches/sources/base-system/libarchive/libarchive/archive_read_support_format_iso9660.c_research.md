# Research: sources/base-system/libarchive/libarchive/archive_read_support_format_iso9660.c

Source group: `group-003630-8c772ba239ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/archive_read_support_format_cab.c`

- **Purpose:** Implements libarchive read support for Microsoft Cabinet (`.cab`) archives, including header parsing, entry iteration, per-folder CFDATA streaming, checksum validation, and decompression for `NONE`, `MSZIP` (deflate), and `LZX`.
- **Important symbols/configuration:**
  - Core state: `struct cab`, `struct cfheader`, `struct cffolder`, `struct cffile`, `struct cfdata`.
  - Compression IDs: `COMPTYPE_NONE`, `COMPTYPE_MSZIP`, `COMPTYPE_QUANTUM` (recognized but unsupported), `COMPTYPE_LZX`.
  - Header/record offsets: `CFHEADER_*`, `CFFOLDER_*`, `CFFILE_*`, `CFDATA_*`.
  - Registration path: `archive_read_support_format_cab()` -> `__archive_read_register_format(...)`.
  - SFX handling: `archive_read_format_cab_bid()`, `cab_skip_sfx()`, `find_cab_magic()`.
  - LZX engine: `struct lzx_dec`, bitstream macros (`lzx_br_*`), Huffman helpers (`lzx_huffman_*`, `lzx_make_huffman_table`), state machine constants `ST_*`.
  - Optional zlib path guarded by `#ifdef HAVE_ZLIB_H`.
- **Dependencies:**
  - Libarchive internals (`archive_read_private.h`, `archive_endian.h`, entry/string conversion APIs).
  - Optional `zlib` for MSZIP.
  - Local LZX implementation embedded in this file (no external LZX dependency).
- **Integration role:**
  - Format module plugged into libarchive’s bidder/header/data/skip/cleanup hooks.
  - Bridges CAB folder/CFDATA model to libarchive’s linear entry data API.
  - Handles charset conversion (`hdrcharset`, UTF-8 name flag) and path separator normalization.
- **Risks and edge cases:**
  - Multi-volume CAB is detected but not supported; split files return failure/warn paths.
  - Complex stateful decompression across CFDATA blocks; subtle bugs can arise in `entry_unconsumed`/`compressed_bytes_remaining` accounting.
  - LZX bit/Huffman state machine is performance-oriented and dense; high maintenance risk.
  - Checksum behavior depends on `DONT_FAIL_ON_CRC_ERROR` compile-time flag.
  - Large set of sanity checks reduce malformed input risk, but failures are often fatal.
- **Study notes:**
  - Read flow in order: bidder -> `cab_read_header` -> `archive_read_format_cab_read_header` -> `cab_read_data`.
  - For debugging extraction mismatches, focus on `cab_next_cfdata`, `cab_minimum_consume_cfdata`, and decompressor-specific `cab_read_ahead_cfdata_*`.
  - LZX decoder is a standalone subsystem with explicit resumable state; treat it separately when auditing.

---

### `sources/base-system/libarchive/libarchive/archive_read_support_format_cpio.c`

- **Purpose:** Implements read support for multiple CPIO variants: binary LE/BE, POSIX odc (`070707`), SVR4 newc/crc (`070701`/`070702`), and afio large ASCII (`070727`).
- **Important symbols/configuration:**
  - Core state: `struct cpio` with `read_header` function pointer selected by bidder.
  - Variant layouts defined via offset/size macros: `bin_*`, `odc_*`, `newc_*`, `afiol_*`.
  - Options: `compat-2x`, `hdrcharset`, `pwb`.
  - Header scanners: `find_newc_header()`, `find_odc_header()` (can skip junk and return `ARCHIVE_WARN`).
  - Parsers: `header_newc`, `header_odc`, `header_afiol`, `header_bin_le`, `header_bin_be`.
  - Hardlink tracking: `struct links_entry`, `record_hardlink()`.
- **Dependencies:**
  - Libarchive read core and locale conversion APIs.
  - No external compression libs; plain archive structure parsing only.
- **Integration role:**
  - Standard libarchive format plugin via `__archive_read_register_format`.
  - Exposes headers and file bodies through libarchive callbacks, including skip behavior and cleanup.
  - Normalizes hardlinks when repeated `(dev, ino)` entries are seen.
- **Risks and edge cases:**
  - Bidding is primarily magic-based with limited deep validation (comments note TODOs).
  - Header finder may silently skip leading garbage; caller receives warning, not immediate failure.
  - Size and pathname guardrails exist (`CPIO_PATHNAME_MAX`, symlink size limit), but malformed numeric fields may still produce odd metadata.
  - `record_hardlink` relies on archive-provided pathname being valid; it hard-fails if missing.
- **Study notes:**
  - Main control path: bid selects parser -> `archive_read_format_cpio_read_header` does generic name/symlink handling.
  - Numeric conversion helpers (`atol8`, `atol16u`) are locale-independent and intentionally permissive (stop at first invalid digit).
  - If analyzing compatibility issues, check `option_pwb` mode-bit adjustments and charset conversion option flow.

---

### `sources/base-system/libarchive/libarchive/archive_read_support_format_empty.c`

- **Purpose:** Minimal format handler that recognizes and represents an empty input stream as `ARCHIVE_FORMAT_EMPTY`.
- **Important symbols/configuration:**
  - Registration in `archive_read_support_format_empty()`.
  - Bid logic: `archive_read_format_empty_bid()` returns bid `1` only when no byte is readable and no better bid exists.
  - Header/data callbacks always return EOF.
- **Dependencies:**
  - Only libarchive core read/entry/private headers; no external libs.
- **Integration role:**
  - Fallback format to produce clean “empty archive” semantics instead of generic failure on zero-byte input.
- **Risks and edge cases:**
  - Very low complexity; risk mostly around bidder ordering/priorities with other formats.
- **Study notes:**
  - Useful as baseline example of minimal libarchive format module lifecycle.

---

### `sources/base-system/libarchive/libarchive/archive_read_support_format_iso9660.c`

- **Purpose:** Implements ISO9660 reader with optional Rock Ridge and Joliet support, including directory graph traversal, path reconstruction, multi-extent files, and optional `zisofs` decompression.
- **Important symbols/configuration:**
  - Core state: `struct iso9660`, `struct file_info`, `struct heap_queue`, CE queue (`read_ce_req`), and optional `struct zisofs`.
  - Descriptor/record macros: PVD/SVD/DR offsets and sizes; strong on-disk validation helpers.
  - Options: `joliet` toggle, `rockridge` toggle.
  - Bidding and descriptor validation: `archive_read_format_iso9660_bid`, `isPVD`, `isSVD`, `isJolietSVD`, `isVDSetTerminator`, etc.
  - Traversal pipeline: `choose_volume` -> `next_entry_seek`/`next_cache_entry` -> `read_children` -> `parse_file_info`.
  - Rock Ridge parsing: `parse_rockridge`, handlers for `NM`, `SL`, `TF`, `ZF`, plus `CE/CL/RE` machinery.
  - Optional zlib path for zisofs under `#ifdef HAVE_ZLIB_H`.
- **Dependencies:**
  - Libarchive core APIs, string conversion (`UTF-16BE` for Joliet).
  - Optional zlib for zisofs block decompression.
- **Integration role:**
  - Full-featured filesystem-like archive reader that maps ISO directory records and extensions to portable `archive_entry`.
  - Uses heaps/queues to maintain mostly forward-only streaming while resolving deferred metadata (CE, RR moved entries).
- **Risks and edge cases:**
  - Complex control flow around Rock Ridge `CL`/`RE`/`rr_moved`; high risk of subtle ordering/path reconstruction bugs.
  - Non-seekable streams can force hardlink fallback or warnings for out-of-order extents.
  - Recursive pathname builders guard against pathological depth (`>1000`) to avoid loops/overflow-like behavior.
  - Zisofs initialization and block pointer validation are strict; malformed compressed metadata fails hard.
  - Many “accept known non-compliance” paths (e.g., reserved bytes tolerance) improve compatibility but enlarge parser surface.
- **Study notes:**
  - For understanding extraction order, focus on `next_cache_entry` and heap behavior (`heap_add_entry` key strategy with collision bits).
  - For metadata correctness issues, inspect `parse_file_info` + `parse_rockridge_*` first.
  - For data-path issues, separate normal reads from `zisofs_read_data` and multi-extent `entry_content` iteration.

