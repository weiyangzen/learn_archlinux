# Research: sources/base-system/libarchive/libarchive/archive_read_support_format_rar5.c

Source group: `group-003632-583375e4b03b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/libarchive/libarchive/archive_read_support_format_rar5.c`

- **Purpose**: Implements libarchive’s RAR5 reader: format detection, header parsing, multi-volume handling, decompression (LZ/Huffman + filters), data streaming, and checksum/encryption status reporting.
- **Important symbols/configuration**:
  - Core state: `struct rar5` with nested `main`, `file`, `cstate`, `bits`, `vol`.
  - Header/block parsing: `process_base_block`, `process_head_main`, `process_head_file`, `parse_block_header`.
  - Decompression pipeline: `process_block` → `do_uncompress_block` → `apply_filters` (`FILTER_DELTA`, `FILTER_E8/E8E9`, `FILTER_ARM`).
  - Multi-volume logic: `advance_multivolume`, `merge_block`, `scan_for_signature`.
  - Integrity/security: `update_crc`, `verify_checksums`, BLAKE2sp support, encrypted entries detected but not decrypted.
  - Build/debug knobs: `CHECK_CRC_ON_SOLID_SKIP`, `DONT_FAIL_ON_CRC_ERROR`, `DEBUG`; fixed dictionary base `g_unpack_window_size`.
- **Dependencies**:
  - libarchive internals: `archive_read_*`, `archive_entry_*`, endian helpers, time conversion.
  - Checksums: zlib `crc32` (or fallback), BLAKE2 (`blake2sp_*`).
  - Memory-heavy internals: circular window buffers, filter deque, “data ready” FIFO.
- **Integration role**:
  - Registered by `archive_read_support_format_rar5()` via `__archive_read_register_format`.
  - Exposes callbacks for bid/options/read_header/read_data/skip/seek/cleanup/capabilities/encryption-query.
  - Works in streaming mode (seek unsupported), including SFX and split archives.
- **Risks**:
  - Very large, stateful parser/decompressor with many transitions (`skip_mode`, `merge_mode`, solid mode), high regression risk.
  - Complex bounds/sanity paths around variable-length integers, block sizes, filter descriptors, and multi-volume merges.
  - Mixed fatal/warn behavior under compile-time macros can mask corruption in some builds.
  - Encryption unsupported: metadata/data-encrypted archives fail during read.
- **Study notes**:
  - Trace lifecycle: `rar5_read_header` → `process_base_block` → `rar5_read_data` → `do_unpack`.
  - Focus on invariants: `bytes_remaining`, `write_ptr/last_write_ptr`, continuous output checks in `push_data_ready`.
  - Review filter queue + sparse output offsets first; these are common bug hotspots.

---

## `sources/base-system/libarchive/libarchive/archive_read_support_format_raw.c`

- **Purpose**: Minimal fallback “raw” format reader that treats input as one regular file entry (`data`) with no archive structure.
- **Important symbols/configuration**:
  - State: `struct raw_info { offset, unconsumed, end_of_file }`.
  - Bid: `archive_read_format_raw_bid` returns `1` for any non-empty stream if nobody outbids.
  - Header/data/skip: emits one synthetic header, streams bytes directly, marks EOF on skip.
- **Dependencies**:
  - libarchive read core (`__archive_read_ahead`, `__archive_read_consume`, `__archive_read_header`).
  - `archive_entry_*` for synthetic metadata.
- **Integration role**:
  - Registered by `archive_read_support_format_raw`.
  - Intended as low-confidence fallback; not included by default in “all formats” due to false-positive potential.
- **Risks**:
  - Easy misclassification if stronger format bids fail due to minor corruption.
  - Only one entry; no metadata semantics beyond defaults.
- **Study notes**:
  - Good reference for libarchive format-callback contract and unconsumed-byte discipline.

---

## `sources/base-system/libarchive/libarchive/archive_read_support_format_tar.c`

- **Purpose**: Full TAR-family reader for old tar, ustar, GNU tar, pax, Solaris/Schily extensions, sparse files, ACL/xattr metadata, and streaming data extraction.
- **Important symbols/configuration**:
  - Core state: `struct tar` (pathname/link/uname/gname buffers, size tracking, sparse map state, charset conversion state, options).
  - Detection: `archive_read_format_tar_bid` validates 512-byte header checksum + structural fields.
  - Header flow: `archive_read_format_tar_read_header` → `tar_read_header` → variant handlers (`header_ustar`, `header_gnutar`, `header_pax_extension`, etc.) → `header_common`.
  - Data flow: sparse-aware `archive_read_format_tar_read_data`, skip via `archive_read_format_tar_skip`.
  - Option keys: `compat-2x`, `hdrcharset`, `mac-ext`, `read_concatenated_archives`.
  - Numeric/time parsing: `tar_atol*`, `pax_time`; checksum tolerant of signed-byte historical tar bug.
  - Sparse support: GNU old format + GNU pax sparse 0.0/0.1/1.0 + SUN holes data.
- **Dependencies**:
  - libarchive internals (`archive_read_private.h`, string conversion, ACL parser, entry/xattr APIs).
  - Charset conversion and ACL conversion routines are deeply integrated.
- **Integration role**:
  - Registered by `archive_read_support_format_tar` (and `archive_read_support_format_gnutar` alias).
  - Acts as primary TAR parser in libarchive with extensive compatibility behavior and warning/fatal triage.
- **Risks**:
  - Extremely broad compatibility surface; many extension paths and partial-failure warning modes.
  - Stateful `unconsumed` management is subtle; mistakes can desynchronize stream reads.
  - Static default inode/dev counters in `archive_read_format_tar_read_header` are process-global in function scope (explicit TODO in code).
  - AppleDouble (`._*`) auto-handling is heuristic and can misclassify ordinary files.
- **Study notes**:
  - Start with `tar_read_header` state machine and header-type sequencing (`x/g/L/K/V/...`).
  - Then study `header_common` size reconciliation rules (`TAR_SIZE_*`) and hardlink-size heuristics.
  - Finally inspect sparse parsing + `archive_read_format_tar_read_data` hole/data iteration for correctness/perf impacts.

