# Research: sources/base-system/libarchive/libarchive/archive_read_support_format_mtree.c

Source group: `group-003631-b260f11ad9e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/libarchive/libarchive/archive_read_support_format_lha.c`

- **Purpose**: Implements libarchive read support for LHA/LZH archives: format bidding, header parsing (levels 0–3), metadata decoding, CRC validation, and payload extraction (stored or LZH-compressed).
- **Important symbols/config**:
  - `struct lha`: per-entry/per-archive state (sizes, times, uid/gid, charset conversion, CRC, decompression flags).
  - `struct lzh_dec`, `struct huffman`: custom LZH decoder state machine, bit-reader cache, Huffman tables/trees, sliding window.
  - Method support: effectively `-lh5-/-lh6-/-lh7-` for LZH decode; `-lh0-/-lz4-` treated as uncompressed.
  - Header parsing entrypoints: `lha_read_file_header_{0,1,2,3}` and `lha_read_file_extended_header`.
  - Charset option: `hdrcharset` via `archive_read_format_lha_options`.
- **Dependencies**: Core libarchive read APIs (`__archive_read_ahead/consume`, format registration), endian/time helpers, archive string conversion (`archive_string_conversion_from_charset`), entry setters, CRC and DOS/NTFS time conversion helpers.
- **Integration role**: Registered by `archive_read_support_format_lha()` as a full format backend (`bid/read_header/read_data/skip/cleanup`). Produces normalized `archive_entry` objects and stream data for upper layers.
- **Risks/edge cases**:
  - Complex bit/Huffman state machine with many malformed-data paths; correctness depends on strict bounds/state checks.
  - Charset conversion failures can make valid byte paths unreadable in current locale.
  - CRC behavior is compile-time sensitive (`DONT_FAIL_ON_CRC_ERROR`).
  - Self-extracting archive scanning and multi-level headers add ambiguity/error surface.
- **Study notes**:
  - Trace one entry end-to-end: bid → level-specific header parse → extended header overrides → read path (`none` vs `lzh`).
  - Focus on `lzh_read_blocks`/`lzh_decode_blocks` state transitions and `entry_unconsumed` consumption discipline.
  - Review precedence of path charset sources: explicit `hdrcharset` vs `EXT_CODEPAGE` vs UTF-16 extended headers.

## `sources/base-system/libarchive/libarchive/archive_read_support_format_mtree.c`

- **Purpose**: Implements reading/parsing of textual `mtree` manifests, turning each spec line into `archive_entry` metadata; optionally reads real filesystem metadata/content when `checkfs` is enabled.
- **Important symbols/config**:
  - `struct mtree`, `struct mtree_entry`, `struct mtree_option` hold parsed manifest, merged options, traversal state.
  - Keyword-presence bitmask `MTREE_HAS_*` drives “spec value vs filesystem fallback” behavior.
  - Format detection: explicit `#mtree` signature or heuristic parser (`detect_form`) including NetBSD form-D (“pathname at end of line”).
  - Global directives: `/set` and `/unset` with per-entry override merging.
  - `checkfs` option toggles on-disk open/stat enrichment.
- **Dependencies**: libarchive rb-tree utilities, linkresolver (`archive_entry_linkresolver_*`), device packing (`archive_pack_dev.h`), POSIX file APIs (`open`, `lstat/fstat`, `read`), digest setters on `archive_entry`.
- **Integration role**: Registered format backend that reads entire manifest up front, then emits one logical entry per request via `read_header`; `read_data` serves content from referenced files if opened.
- **Risks/edge cases**:
  - Entire manifest buffered in memory; very large manifests can be expensive (though `MAX_LINE_LEN` caps line size).
  - `checkfs` may open/stat paths from manifest (security-sensitive if input is untrusted).
  - Mixed/ambiguous form-D vs normal entries can fail detection.
  - Parsing tolerates some issues as warnings (e.g., unknown keys/types), potentially masking strict validation expectations.
- **Study notes**:
  - Understand precedence model: global options → entry options → duplicate full-path line overrides.
  - Review `parse_keyword` coverage and which flags suppress filesystem fallback (`NOCHANGE`, explicit `HAS_*` bits).
  - Follow `current_dir` handling for relative entries and special `..` behavior in `read_header`.

## `sources/base-system/libarchive/libarchive/archive_read_support_format_rar.c`

- **Purpose**: Implements RAR (v3-style) reader: signature/header parsing, metadata extraction, optional multi-volume handling, stored-data reading, and compressed-data decoding (LZSS + optional PPMd + limited VM filters).
- **Important symbols/config**:
  - `struct rar`: central state (RAR headers, entry sizes/flags, decode state, CRC, multi-volume offsets, charset converters, bit-reader).
  - Header/flag constants: `MARK_HEAD/MAIN_HEAD/FILE_HEAD/...`, `MHD_*`, `FHD_*`, compression method constants.
  - Bit-reader macros (`rar_br_*`) and Huffman code builder (`create_code`, `make_table`, `read_next_symbol`).
  - Decode pipeline: `read_data_compressed` → `parse_codes`/`expand` → LZSS window copy → optional filter VM execution.
  - Encryption capability reporting implemented, but encrypted data/headers are not actually supported for extraction.
- **Dependencies**: libarchive core read APIs, CRC32 (`zlib` or fallback), PPMd (`archive_ppmd7_private.h`), endian helpers, locale conversion for filenames, seek support hooks.
- **Integration role**: Registered with extra callbacks for capabilities, encrypted-entry detection, and seek (`archive_read_format_rar_seek_data` for stored entries). Handles SFX scanning and multivolume continuation.
- **Risks/edge cases**:
  - Very high complexity decoder path (Huffman, LZSS, PPMd, VM filters) with many malformed-input failure points.
  - Solid archives are explicitly unsupported (fatal); encrypted entries are detected but unsupported.
  - Multivolume + seek bookkeeping (`dbo`, cursor) is intricate and error-prone.
  - Recursive compressed read path guarded by `MAX_COMPRESS_DEPTH`, indicating prior concern about runaway recursion.
- **Study notes**:
  - Start from header loop (`archive_read_format_rar_read_header`) to map transitions among MARK/MAIN/FILE/NEWSUB/ENDARC.
  - For decompression, study `parse_codes` and `expand` symbol semantics before VM filter path.
  - Validate which filters are actually supported: only known fingerprints (`delta`, `e8/e9`, `rgb`, `audio`), others fail.

