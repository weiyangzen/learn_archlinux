# Research: sources/base-system/libarchive/libarchive/archive_read_support_filter_compress.c

Source group: `group-003628-89f26ec1fd14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/archive_read_disk_windows.c`
- **Purpose:** Windows-specific `archive_read_disk` backend that walks filesystem trees, emits `archive_entry` metadata, and streams file payloads (including sparse files) from disk.
- **Important symbols/config:** `struct tree`, `tree_next()` state machine (`TREE_REGULAR/POSTDESCENT/POSTASCENT`), symlink modes (`L/P/H`), overlapped I/O (`MAX_OVERLAPPED`, `start_next_async_read()`), sparse handling (`setup_sparse*()`), filesystem tracking (`update_current_filesystem()`), atime restore (`needsRestoreTimes`, `close_and_restore_time()`), env toggles `LIBARCHIVE_DIRECT_IO` and `LIBARCHIVE_ASYNC_IO`.
- **Dependencies:** Win32 APIs (`CreateFileW/2`, `FindFirstFileW`, `DeviceIoControl`, `GetOverlappedResult`, `GetDiskFreeSpaceW`, `SetFileTime`), libarchive internals (`archive_read_disk_private.h`, `archive_time_private.h`, matching callbacks), Windows reparse-point structs.
- **Integration role:** Implements the `archive_read_disk` vtable (`next_header`, `data_block`, open/close/free), providing metadata + content for extract/copy operations and honoring libarchive matching/filter callbacks.
- **Risks:** Complex async path and sparse/block alignment are error-prone; symlink/reparse handling differs by Windows version/SDK; partial failures return mixed severities (`FAILED` vs `FATAL`); timestamp restoration may fail silently for some link/file cases.
- **Study notes:** Trace flow `archive_read_disk_open*()` -> `next_entry()` -> `_archive_read_data_block()`; verify behavior around mount traversal (`ARCHIVE_READDISK_NO_TRAVERSE_MOUNTS`) and loop prevention (`tree_target_is_same_as_parent`).

### `sources/base-system/libarchive/libarchive/archive_read_extract.3`
- **Purpose:** Manpage for high-level extraction helpers `archive_read_extract*`.
- **Important symbols/config:** `archive_read_extract()`, `archive_read_extract2()`, progress callback API, flag pass-through to `archive_write_disk_set_options()`.
- **Dependencies:** Documents coupling to `archive_write_disk_*` APIs.
- **Integration role:** User-facing contract for convenience extraction pipeline.
- **Risks:** Documentation mentions adjacent APIs (e.g., skip-file setup) but implementation split across multiple C files; readers must map return-code semantics carefully.
- **Study notes:** Cross-read with `archive_read_extract.c`/`archive_read_extract2.c` to see actual error propagation and callback timing.

### `sources/base-system/libarchive/libarchive/archive_read_extract.c`
- **Purpose:** Thin convenience wrapper implementing `archive_read_extract()`.
- **Important symbols/config:** `__archive_read_get_extract()`, lazy creation of `archive_write_disk_new()`, `archive_write_disk_set_standard_lookup()`, per-call `archive_write_disk_set_options(flags)`.
- **Dependencies:** `archive_read_private.h` extract state; `archive_write_disk` APIs.
- **Integration role:** Bridges read-side iteration to write-disk restoration with minimal user boilerplate.
- **Risks:** Reuses a persistent `archive_write_disk` object, so caller expectations about per-entry state must rely on write-side semantics.
- **Study notes:** Real extraction logic lives in `archive_read_extract2()`.

### `sources/base-system/libarchive/libarchive/archive_read_extract2.c`
- **Purpose:** Core implementation that writes one read entry to a provided destination archive writer.
- **Important symbols/config:** `__archive_read_get_extract()`, `archive_read_extract_cleanup()`, `copy_data()` loop (`archive_read_data_block` -> `archive_write_data_block`), progress callback storage/invocation.
- **Dependencies:** `archive_read_private.h` (`struct archive_read_extract`), `archive_write_*` and `archive_write_disk_set_skip_file`.
- **Integration role:** Main read->write transfer path used by `archive_read_extract()` and advanced callers providing custom writer/config.
- **Risks:** Return normalization clamps some errors to `ARCHIVE_WARN`; first-error/worst-error merge logic can be subtle; callback frequency tied to block loop (not per-byte).
- **Study notes:** Understand skip-file protection path (`a->skip_file_set`) to avoid self-overwrite during extraction.

### `sources/base-system/libarchive/libarchive/archive_read_filter.3`
- **Purpose:** Manpage for enabling decompression filters in read pipelines.
- **Important symbols/config:** `archive_read_support_filter_*`, `*_all`, `*_by_code`, `*_program`, `*_program_signature`.
- **Dependencies:** Reflects registered filter bidder infrastructure.
- **Integration role:** Public API contract for configuring filter detection/decompression.
- **Risks:** Notes static-link size impact of `*_by_code`; external-program fallback behavior can vary by build/runtime availability.
- **Study notes:** Pair with `archive_read_support_filter_all.c` and individual filter source files for actual fallback/warning behavior.

### `sources/base-system/libarchive/libarchive/archive_read_format.3`
- **Purpose:** Manpage for enabling archive format readers.
- **Important symbols/config:** `archive_read_support_format_*`, `*_all`, `*_by_code`, `empty`, `raw`.
- **Dependencies:** Corresponds to format bidder/descriptor registration in read core.
- **Integration role:** Defines how clients choose auto-detected vs selective format support.
- **Risks:** `raw` intentionally excluded from `_all`; misuse can mask damaged archives.
- **Study notes:** Align with `archive_read_set_format.c` when forcing a known format after probing.

### `sources/base-system/libarchive/libarchive/archive_read_free.3`
- **Purpose:** Manpage for shutdown lifecycle (`close`, deprecated `finish`, `free`).
- **Important symbols/config:** `archive_read_close`, `archive_read_free`, compatibility note for `archive_read_finish`.
- **Dependencies:** Read object lifecycle.
- **Integration role:** Clarifies cleanup contract and return-value behavior.
- **Risks:** Historical version notes can be stale relative to modern release timelines.
- **Study notes:** Check actual core free/close code when debugging teardown/resource leaks.

### `sources/base-system/libarchive/libarchive/archive_read_header.3`
- **Purpose:** Manpage for iterating archive entries.
- **Important symbols/config:** `archive_read_next_header()` vs `archive_read_next_header2()`.
- **Dependencies:** `archive_entry` allocation/reuse behavior.
- **Integration role:** Core streaming entry-read API contract.
- **Risks:** Reused internal entry object in `next_header()` can surprise callers that retain pointers.
- **Study notes:** Use `next_header2()` with caller-owned entry for explicit lifecycle.

### `sources/base-system/libarchive/libarchive/archive_read_new.3`
- **Purpose:** Documents constructor for read archive handle.
- **Important symbols/config:** `archive_read_new()`.
- **Dependencies:** Overall read API sequence (`support_*`, `open_*`, `next_header`).
- **Integration role:** First step in client setup.
- **Risks:** Minimal doc; operational requirements are spread across related manpages.
- **Study notes:** Treat as anchor doc, then consult open/filter/format pages.

### `sources/base-system/libarchive/libarchive/archive_read_open.3`
- **Purpose:** Manpage for opening archives via generic callbacks or convenience helpers (fd/file/filename/memory).
- **Important symbols/config:** callback prototypes (`open/read/skip/close`), `archive_read_open2()`, seek/skip behavior.
- **Dependencies:** Client-provided I/O callbacks and libarchive callback registration.
- **Integration role:** Defines the ingress interface for all read backends.
- **Risks:** Callback contracts are strict; incorrect EOF/error signaling causes subtle parser failures.
- **Study notes:** Compare with `archive_read_open_*` C implementations for edge-case behavior (stdin, flush-on-close, seekability).

### `sources/base-system/libarchive/libarchive/archive_read_open_fd.c`
- **Purpose:** `archive_read_open_fd()` implementation using POSIX fd callbacks.
- **Important symbols/config:** `struct read_fd_data`, `file_read`, `file_skip`, `file_seek`, `file_close`; skip optimization only for regular files; Windows/Cygwin `O_BINARY`.
- **Dependencies:** `read/lseek/fstat`, callback setters (`archive_read_set_*_callback`), `archive_read_open1()`.
- **Integration role:** Lightweight adapter for caller-managed fd sources.
- **Risks:** `file_seek` returns `ARCHIVE_FAILED` for `ESPIPE` but `ARCHIVE_FATAL` otherwise; skip disables itself after first non-ESPIPE seek error.
- **Study notes:** Good reference for implementing custom callback data sources with safe overflow handling on seek/skip sizes.

### `sources/base-system/libarchive/libarchive/archive_read_open_file.c`
- **Purpose:** `archive_read_open_FILE()` implementation for `FILE *`.
- **Important symbols/config:** `struct read_FILE_data`, fixed default `block_size` 128 KiB, `FILE_read/skip/seek`, regular-file skip enablement.
- **Dependencies:** stdio + platform-specific `ftello/fseeko/_fseeki64` paths.
- **Integration role:** Convenience adapter for stdio streams.
- **Risks:** Less explicit error detail than fd path; skip falls back silently when capability uncertain.
- **Study notes:** Mirrors fd logic but with stdio portability branches.

### `sources/base-system/libarchive/libarchive/archive_read_open_filename.c`
- **Purpose:** Filename-based opener supporting multi-file sequences and wide-char paths.
- **Important symbols/config:** `archive_read_open_filename*`, `archive_read_open_filenames*`, `struct read_file_data` with `filename_type` (`STDIN/MBS/WCS`), callbacks including `switch` for multi-source chaining.
- **Dependencies:** OS `open/_wopen`, `lseek`, device probes (`ioctl` branches), `archive_string` conversion helpers.
- **Integration role:** Common top-level API for reading from path(s), including stdin and platform-specific path handling.
- **Risks:** Complex platform matrix and device heuristics; flush-on-close behavior differs by file type; typo in error string (`Unexpedted`) indicates low-touch path.
- **Study notes:** Important for understanding libarchive’s disk-like optimization strategy and why block size gets rounded to powers of two.

### `sources/base-system/libarchive/libarchive/archive_read_open_memory.c`
- **Purpose:** In-memory archive reader backend, mainly for tests and simple in-process buffers.
- **Important symbols/config:** `archive_read_open_memory2()` with `read_size` chunking, pointer-based `read/skip/seek`.
- **Dependencies:** callback framework only.
- **Integration role:** Zero-I/O adapter feeding libarchive from static memory.
- **Risks:** `seek` clamps and returns `ARCHIVE_FAILED` on bounds violations; chunked mode intentionally non-optimal for production.
- **Study notes:** Useful harness for deterministic tests of parser/filter behavior.

### `sources/base-system/libarchive/libarchive/archive_read_private.h`
- **Purpose:** Internal read-core definitions for filter/format bidding, client callbacks, extract state, passphrase handling.
- **Important symbols/config:** `struct archive_read`, `archive_read_filter(_bidder)`, format descriptor vtable, `struct archive_read_extract`, registration helpers (`__archive_read_register_*`), data/seek/consume internals.
- **Dependencies:** Internal headers (`archive_private.h`, `archive_string.h`) and build guards (`__LIBARCHIVE_BUILD`).
- **Integration role:** Central ABI for all read modules (formats, filters, openers, extract helpers).
- **Risks:** Fixed-size bidder/format arrays (`16`) can be a scaling limit; heavy coupling means field changes ripple widely.
- **Study notes:** Start here to map call graph and ownership rules before modifying any read module.

### `sources/base-system/libarchive/libarchive/archive_read_set_format.c`
- **Purpose:** Force-selects a specific archive format by code.
- **Important symbols/config:** `archive_read_set_format()`, `ARCHIVE_FORMAT_BASE_MASK` switch to canonical name string, scan in `a->formats[]`, warning if format already set.
- **Dependencies:** `archive_read_support_format_by_code()` and registered format descriptors.
- **Integration role:** Lets callers bypass format bidding after prior knowledge/probe.
- **Risks:** Name matching against registered formats is string-based; mismatches yield programmer-error fatal.
- **Study notes:** Return combines `r1/r2` (support result vs preexisting format warning), so callers should not treat non-OK as always fatal.

### `sources/base-system/libarchive/libarchive/archive_read_set_options.3`
- **Purpose:** Manpage for module option setting (`filter`, `format`, combined, string parser).
- **Important symbols/config:** option syntaxes (`opt`, `opt=val`, `!opt`, `module:...`) and module-specific options (tar/zip/cpio/etc.).
- **Dependencies:** Option dispatch internals in `_archive_set_option[s]`.
- **Integration role:** User-facing tuning surface for format/filter readers.
- **Risks:** Option support is module-dependent and may fail silently at module granularity unless return codes are checked.
- **Study notes:** Keep in sync with actual module `options` handlers to avoid doc drift.

### `sources/base-system/libarchive/libarchive/archive_read_set_options.c`
- **Purpose:** Read-side implementation of option dispatch wrappers.
- **Important symbols/config:** `archive_read_set_{format,filter,option,options}`, internal callbacks `archive_set_format_option`, `archive_set_filter_option`, special sentinel `ARCHIVE_WARN - 1` for “module name not matched”.
- **Dependencies:** `archive_options_private.h` generic parser helpers; `archive_read_private.h` format table.
- **Integration role:** Bridges public API to per-format `options()` hooks.
- **Risks:** Filter-option path currently stubbed (`ARCHIVE_WARN` unless module mismatch), so many filter options are effectively unsupported here.
- **Study notes:** Key file for understanding why some documented options apply only to formats, not filters.

### `sources/base-system/libarchive/libarchive/archive_read_support_filter_all.c`
- **Purpose:** Convenience enabler for all known read filters.
- **Important symbols/config:** sequential calls to each `archive_read_support_filter_*`; deprecated compatibility alias `archive_read_support_compression_all`.
- **Dependencies:** all individual filter registration units.
- **Integration role:** one-shot setup path commonly used by CLI/frontends.
- **Risks:** Always returns `ARCHIVE_OK` and clears warning state, which intentionally hides partial/fallback support details.
- **Study notes:** If strict capability checks matter, enable filters individually instead of using `_all`.

### `sources/base-system/libarchive/libarchive/archive_read_support_filter_by_code.c`
- **Purpose:** Enables one filter from numeric filter code.
- **Important symbols/config:** switch on `ARCHIVE_FILTER_*`; unsupported code returns `ARCHIVE_FATAL`.
- **Dependencies:** individual filter registration functions.
- **Integration role:** format/filter replay optimization when filter code already known.
- **Risks:** No support for `ARCHIVE_FILTER_PROGRAM` (as documented elsewhere); fatal on unknown values.
- **Study notes:** Pair with `archive_read_filter.3` static-link size warning.

### `sources/base-system/libarchive/libarchive/archive_read_support_filter_bzip2.c`
- **Purpose:** Bzip2 filter bidder + decompressor integration.
- **Important symbols/config:** signature bid (`BZh` + block marker), dual mode (libbz2 path vs external `bzip2 -d`), state with reusable output block.
- **Dependencies:** optional `bzlib`, read filter vtable internals, program fallback helper `__archive_read_program`.
- **Integration role:** Adds bzip2 decode support into filter chain.
- **Risks:** Handles concatenated streams by re-bidding/re-init; malformed/truncated handling depends on zlib-like state machine accuracy.
- **Study notes:** Good exemplar of “detect even without built-in decoder” pattern used across filters.

### `sources/base-system/libarchive/libarchive/archive_read_support_filter_compress.c`
- **Purpose:** Built-in `.Z` (LZW “compress”) decoder.
- **Important symbols/config:** custom dictionary decoder (`prefix/suffix`, code-width growth, optional reset code), `getbits()` bitstream reader.
- **Dependencies:** no external decompression library; core filter APIs.
- **Integration role:** Supports legacy Unix compress archives without external tools.
- **Risks:** Bit-level/dictionary logic is intricate; malformed code handling is critical to avoid invalid memory/pathological loops.
- **Study notes:** This file is algorithm-heavy; verify edge cases around reset sections and max code width before changes.

### `sources/base-system/libarchive/libarchive/archive_read_support_filter_grzip.c`
- **Purpose:** grzip detection and external-program decompression wrapper.
- **Important symbols/config:** fixed magic `grzip_magic`, init via `grzip -d`.
- **Dependencies:** no built-in decoder; relies on external binary.
- **Integration role:** optional filter support with warn-level capability.
- **Risks:** Runtime dependency on external command; only header-based bid confidence.
- **Study notes:** Minimal implementation; mostly registration glue.

### `sources/base-system/libarchive/libarchive/archive_read_support_filter_gzip.c`
- **Purpose:** gzip filter with header parsing, optional metadata extraction, and zlib inflate path (or external fallback).
- **Important symbols/config:** `peek_at_header()`, optional filename/mtime capture, `consume_header()/consume_trailer()`, multi-member stream handling in `gzip_filter_read()`.
- **Dependencies:** optional `zlib`, endian helpers, filter vtable.
- **Integration role:** primary gzip decompression module in read pipeline.
- **Risks:** Trailer CRC/size verification marked TODO (not fully enforced here); header optional fields can be huge (bounded with constants but still attack surface).
- **Study notes:** Important for understanding how entry metadata can come from compression header (`read_header` callback).

### `sources/base-system/libarchive/libarchive/archive_read_support_filter_lrzip.c`
- **Purpose:** lrzip detection and external-program decoding.
- **Important symbols/config:** magic `"LRZI"`, version sanity check (`major==0`, minor 6..10), command `lrzip -d -q`.
- **Dependencies:** external `lrzip` binary.
- **Integration role:** filter registration with warn-only capability.
- **Risks:** Version gate may reject newer formats unless updated.
- **Study notes:** Lightweight header validator; no built-in decompressor path.

### `sources/base-system/libarchive/libarchive/archive_read_support_filter_lz4.c`
- **Purpose:** LZ4 decoder supporting modern frame, legacy frame, and skippable frames; external fallback if liblz4 absent.
- **Important symbols/config:** magic constants (`LZ4_MAGICNUMBER`, `LZ4_LEGACY`, skippable range), stage machine (`SELECT_STREAM`, `READ_*`), descriptor flags, optional checksums via xxhash, independent vs dependent block decode.
- **Dependencies:** optional `liblz4`, `archive_xxhash`, endian helpers.
- **Integration role:** Robust LZ4 read filter with multi-frame stream traversal.
- **Risks:** Large/complex state machine; zstd shares skippable magic so misdetection avoidance relies on later frame checks; checksum enforcement can be compiled out (`DONT_FAIL_ON_CRC_ERROR`).
- **Study notes:** Review stage transitions and unconsumed-byte accounting when debugging truncation/corruption reports.

### `sources/base-system/libarchive/libarchive/archive_read_support_filter_lzop.c`
- **Purpose:** lzop filter with built-in decode when LZO present, else external fallback.
- **Important symbols/config:** lzop magic/header parsing (`consume_header`), per-block metadata (`consume_block_info`), checksum modes (CRC32/Adler32), block size cap (`MAX_BLOCK_SIZE`), `lzo1x_decompress_safe`.
- **Dependencies:** optional LZO libs, optional zlib for checksum, filter APIs.
- **Integration role:** Handles lzop-compressed streams including stream/block checksum validation.
- **Risks:** Header/version/flag parsing is intricate; conditional checksum strictness (`DONT_FAIL_ON_CRC_ERROR`) changes integrity guarantees.
- **Study notes:** Useful comparison point versus LZ4/gzip for how libarchive handles per-block checksum-bearing formats.

### `sources/base-system/libarchive/libarchive/archive_read_support_filter_none.c`
- **Purpose:** No-op enabler for uncompressed streams.
- **Important symbols/config:** `archive_read_support_filter_none()` returns `ARCHIVE_OK`; deprecated alias for old compression API.
- **Dependencies:** read core implicitly handles uncompressed data.
- **Integration role:** API completeness/backward compatibility.
- **Risks:** None functionally; mainly historical API shim.
- **Study notes:** Confirms that “none” is always available and requires no bidder registration.

