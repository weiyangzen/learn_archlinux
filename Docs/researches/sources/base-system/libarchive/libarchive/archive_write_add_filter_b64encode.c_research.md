# Research: sources/base-system/libarchive/libarchive/archive_write_add_filter_b64encode.c

Source group: `group-003635-dff1b188b061`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/archive_windows.c`
- **Purpose:** Windows compatibility layer for libarchive internals, wrapping POSIX-like file/stat/read/write/path behavior over Win32 APIs.
- **Key symbols/config:** `__la_open/__la_wopen/__la_read/__la_write/__la_stat/__la_fstat`, `__la_win_permissive_name[_w]` (`\\?\` long-path support), `__hstat` (custom stat from handle), `__la_dosmaperr` (Win32 error→`errno`), path separator normalization via `__la_win_entry_in_posix_pathseparator`.
- **Dependencies:** Win32 APIs (`CreateFile*`, `ReadFile`, `WriteFile`, `GetFileInformationByHandle`, etc.), libarchive internals (`archive_entry`, `archive_wstring`, time conversion helpers), CRT fd bridge (`_get_osfhandle`, `_open_osfhandle`).
- **Integration role:** Enables the rest of libarchive code to call POSIX-like APIs/macros uniformly on Windows, including long paths and directory handle opens.
- **Risks:** inode/dev emulation is lossy (`getino` hashes 64→32 bits); many edge-case mappings depend on Win32 error semantics; long-path/device-path handling is fragile; permission/exec-bit heuristics (`.exe/.cmd/.bat/.com`) are approximation.
- **Study notes:** Focus on `la_CreateFile` fallback flow, `__hstat` field synthesis, and separator rewrite clone-vs-inplace behavior.

### `sources/base-system/libarchive/libarchive/archive_windows.h`
- **Purpose:** Internal header that remaps POSIX calls/types/macros to Windows equivalents for libarchive/libarchive_test builds.
- **Key symbols/config:** Macro aliases (`open`→`__la_open`, `stat`/`fstat` wrappers, `read`/`write` wrappers), missing POSIX constants/mode bits, prototypes for Windows shim functions, UWP/old-MSVC compatibility shims.
- **Dependencies:** `<windows.h>`, CRT headers, `archive_platform_stat.h`, compiler conditionals (`__BORLANDC__`, `__WATCOMC__`, MinGW, MSVC).
- **Integration role:** Central translation layer so portable libarchive code compiles with minimal `#ifdef` spread.
- **Risks:** Heavy macro substitution can hide behavior differences and surprise callers; off_t width mismatch concerns are noted in-file TODOs; legacy toolchain branches increase maintenance complexity.
- **Study notes:** Track where `open/stat/lseek` macros are active; verify callsites that assume true POSIX semantics.

### `sources/base-system/libarchive/libarchive/archive_write.3`
- **Purpose:** High-level man page describing archive-writing lifecycle API.
- **Key symbols/config:** Flow: `archive_write_new` → add format/filter/options → `archive_write_open` → per-entry `archive_write_header` + `archive_write_data` → `archive_write_free`.
- **Dependencies:** References companion manpages (`archive_write_filter`, `archive_write_format`, etc.).
- **Integration role:** User-facing contract for the core writer implementation in `archive_write.c` and filter modules.
- **Risks:** Example uses simple callbacks and minimal error handling; platform-dependent extension-based format/filter auto-selection can surprise users.
- **Study notes:** Keep this as semantic baseline when reviewing state machine and callback ordering in code.

### `sources/base-system/libarchive/libarchive/archive_write.c`
- **Purpose:** Core write-side engine: archive object lifecycle, filter chain orchestration, client I/O buffering, state transitions.
- **Key symbols/config:** `archive_write_new`, `archive_write_open2`, `_archive_write_close/free/header/data/finish_entry`; filter chain helpers (`__archive_write_allocate_filter`, open/flush/close/free); block controls (`bytes_per_block`, `bytes_in_last_block`); skip-self guard (`archive_write_set_skip_file`).
- **Dependencies:** `archive_write_private.h`, format callbacks (`format_init/write_header/write_data/finish_entry/close/free`), client callbacks.
- **Integration role:** Hub between format modules and filter modules; all write operations pass through this state machine and filter pipeline.
- **Risks:** Callback contract violations (writer returning 0/overrun) become fatal; block padding math in close path must stay consistent with docs; state correctness is critical (`ARCHIVE_STATE_*`).
- **Study notes:** Understand recursive filter-open order (tail-first), boundary flush before each header, and final-block behavior in `archive_write_client_close`.

### `sources/base-system/libarchive/libarchive/archive_write_add_filter.c`
- **Purpose:** Dispatch by numeric filter code to concrete `archive_write_add_filter_*` function.
- **Key symbols/config:** `codes[]` table mapping `ARCHIVE_FILTER_*` constants.
- **Dependencies:** Individual filter add functions linked elsewhere.
- **Integration role:** Generic API endpoint for callers selecting filter by enum code.
- **Risks:** Table drift if new filters are added but not registered here.
- **Study notes:** Compare with by-name dispatcher for parity.

### `sources/base-system/libarchive/libarchive/archive_write_add_filter_b64encode.c`
- **Purpose:** Implements base64-encoding output filter (UU-family code path).
- **Key symbols/config:** `private_b64encode`, options `mode`/`name`, line chunk size `LBYTES=57`, framing (`begin-base64 ...`, trailer `====`).
- **Dependencies:** `archive_string` helpers, downstream filter write.
- **Integration role:** Text armor filter, usually outermost after archival formatting.
- **Risks:** Buffer memmove on flush thresholds may be costly; shares `ARCHIVE_FILTER_UU` code value with uuencode (intentional aliasing).
- **Study notes:** Compare framing and chunking differences vs uuencode implementation.

### `sources/base-system/libarchive/libarchive/archive_write_add_filter_by_name.c`
- **Purpose:** Dispatch filter setup by string name.
- **Key symbols/config:** `names[]` mapping (`gzip`, `xz`, `zstd`, etc.).
- **Dependencies:** String compare and per-filter add functions.
- **Integration role:** Option-driven/runtime user configuration path.
- **Risks:** Unknown names force archive fatal state; case-sensitive matching.
- **Study notes:** Ensure names list stays aligned with docs and code-based dispatch list.

### `sources/base-system/libarchive/libarchive/archive_write_add_filter_bzip2.c`
- **Purpose:** bzip2 writer filter with in-process libbz2 path and external-program fallback.
- **Key symbols/config:** option `compression-level` (`0` normalized to `1`), `drive_compressor`, fallback via `__archive_write_program_*`.
- **Dependencies:** `bzlib` when available; otherwise external `bzip2`.
- **Integration role:** Standard compression stage in filter chain.
- **Risks:** Different behavior/error surfaces between library and external modes; `bzlib` const-incorrect API workaround casts.
- **Study notes:** Track availability guards (`HAVE_BZLIB_H && BZ_CONFIG_ERROR`) to understand build-time feature matrix.

### `sources/base-system/libarchive/libarchive/archive_write_add_filter_compress.c`
- **Purpose:** Native historic `.Z` (“compress”/LZW) encoder filter.
- **Key symbols/config:** LZW tables (`HSIZE`, `FIRST`, `CLEAR`), adaptive reset by compression ratio (`CHECK_GAP`), bit-packing routines.
- **Dependencies:** None external; pure internal algorithm implementation.
- **Integration role:** Legacy format compatibility filter.
- **Risks:** Complex bitstream/state logic is bug-prone; large static tables and old algorithm path likely lightly exercised.
- **Study notes:** Validate header bytes (`0x1f 0x9d 0x90`) and CLEAR-code transition behavior.

### `sources/base-system/libarchive/libarchive/archive_write_add_filter_grzip.c`
- **Purpose:** grzip filter wrapper via external program only.
- **Key symbols/config:** minimal options handler (always `ARCHIVE_WARN` unhandled), open command `"grzip"`.
- **Dependencies:** external executable through `__archive_write_program_*`.
- **Integration role:** Optional compression backend when installed on host.
- **Risks:** Runtime dependency on tool presence; no internal implementation fallback details beyond launch failure.
- **Study notes:** Similar structural pattern to other external-only filters (lrzip).

### `sources/base-system/libarchive/libarchive/archive_write_add_filter_gzip.c`
- **Purpose:** gzip filter with zlib implementation and external gzip fallback.
- **Key symbols/config:** options `compression-level`, `timestamp`, `original-filename`; manual gzip header/trailer handling; CRC32 + input-size trailer.
- **Dependencies:** zlib (`deflate`, `crc32`) or external `gzip`.
- **Integration role:** Most common compression filter path.
- **Risks:** Header metadata handling differs by options/fallback mode; `original-filename` limited by buffer space; fallback CLI flags may vary by platform gzip.
- **Study notes:** Review `drive_compressor` loop semantics and trailer generation correctness.

### `sources/base-system/libarchive/libarchive/archive_write_add_filter_lrzip.c`
- **Purpose:** lrzip compression via external program wrapper.
- **Key symbols/config:** options `compression` type (`lzma/bzip2/gzip/lzo/none/zpaq`) and `compression-level`; command-line synthesis.
- **Dependencies:** external `lrzip`.
- **Integration role:** Optional high-ratio compression path.
- **Risks:** No in-process API path; command construction must stay consistent with lrzip CLI behavior.
- **Study notes:** Useful example of richer option mapping in program-based filters.

### `sources/base-system/libarchive/libarchive/archive_write_add_filter_lz4.c`
- **Purpose:** lz4 frame encoder filter with in-process liblz4 path and external fallback.
- **Key symbols/config:** frame flags (`block_independence`, checksums, block size), options (`compression-level`, checksum toggles, `block-size`, `block-dependence`), xxhash frame/block checksums.
- **Dependencies:** liblz4/liblz4hc + xxhash shim; or external `lz4`.
- **Integration role:** Fast compression filter with configurable frame behavior.
- **Risks:** Many version-conditional API branches (`LZ4_VERSION_*`); dependent-block mode dictionary handling is subtle; high-compression requires `lz4hc`.
- **Study notes:** Follow stream descriptor writing and block write path (`lz4_write_one_block`) first, then dependency mode dictionary transitions.

### `sources/base-system/libarchive/libarchive/archive_write_add_filter_lzop.c`
- **Purpose:** lzop filter with liblzo implementation or external fallback.
- **Key symbols/config:** option `compression-level`; internal block-based format writer includes custom lzop header creation, per-block checksums, and endmark.
- **Dependencies:** liblzo (`lzo1x_*`, `lzo_adler32`) or external `lzop`.
- **Integration role:** Optional lzo-compatible compressed stream generation.
- **Risks:** Internal header fields/version constants are hand-managed; method-level mapping is nontrivial; fallback mode behavior differs from internal format-writing path.
- **Study notes:** Examine `make_header` and `drive_compressor` to understand exact emitted lzop structure.

### `sources/base-system/libarchive/libarchive/archive_write_add_filter_none.c`
- **Purpose:** No-op “none” filter/compression API compatibility.
- **Key symbols/config:** `archive_write_add_filter_none` and legacy `archive_write_set_compression_none` both return `ARCHIVE_OK`.
- **Dependencies:** none.
- **Integration role:** Explicitly selects no compression while keeping API uniform.
- **Risks:** None significant.
- **Study notes:** Useful baseline/control path when debugging filter pipelines.

### `sources/base-system/libarchive/libarchive/archive_write_add_filter_program.c`
- **Purpose:** Generic “pipe through external program” filter plus reusable program I/O helpers used by multiple fallback filters.
- **Key symbols/config:** `archive_write_add_filter_program`, `__archive_write_program_allocate/open/write/close/free`, child process buffering and duplex pipe handling.
- **Dependencies:** process/fork abstraction (`filter_fork.h`, `__archive_create_child`, `__archive_check_child`), OS `read/write/waitpid`.
- **Integration role:** Shared infrastructure for external compressor backends (`gzip`, `bzip2`, `grzip`, etc. fallback modes).
- **Risks:** Deadlock/error-handling complexity in bidirectional pipe draining; child exit-status handling is strict (`status != 0` fatal).
- **Study notes:** Understand `child_write` loop and why stdout draining interleaves with stdin writes.

### `sources/base-system/libarchive/libarchive/archive_write_add_filter_uuencode.c`
- **Purpose:** uuencode output filter.
- **Key symbols/config:** `private_uuencode`, options `mode`/`name`, `LBYTES=45`, framing (`begin ...`, trailer `` `\nend\n``), octal parser `atol8`.
- **Dependencies:** `archive_string`, downstream filter chain.
- **Integration role:** Text-safe encoding filter for binary archive streams.
- **Risks:** Uses shared `ARCHIVE_FILTER_UU` code with b64 variant; buffering/memmove overhead similar to base64 filter.
- **Study notes:** Contrast encoding alphabet/padding behavior vs base64 implementation.

### `sources/base-system/libarchive/libarchive/archive_write_add_filter_xz.c`
- **Purpose:** xz/lzma/lzip filters using liblzma (or fatal unsupported when absent).
- **Key symbols/config:** shared `common_setup`; options `compression-level`, `threads`; filter code selects stream type (`XZ`, `LZMA-alone`, `lzip` raw+custom header/trailer); `drive_compressor`.
- **Dependencies:** liblzma APIs (`lzma_stream_encoder[_mt]`, `lzma_alone_encoder`, `lzma_raw_encoder`, `lzma_code`).
- **Integration role:** Main high-compression in-process backend for xz/lzma/lzip outputs.
- **Risks:** Multiple format-specific branches in one file increase coupling; thread option behavior depends on liblzma feature/version.
- **Study notes:** Lzip path has unique dict-size encoding and trailer composition; study separately from xz/lzma flow.

### `sources/base-system/libarchive/libarchive/archive_write_add_filter_zstd.c`
- **Purpose:** zstd filter with modern in-process streaming path and external fallback.
- **Key symbols/config:** options `compression-level`, `threads`, `long`, plus frame-splitting controls (`frame-per-file`, min/max frame in/out); internal state machine (`running/finishing/resetting`).
- **Dependencies:** zstd streaming API (`ZSTD_CStream`, params) or external `zstd`.
- **Integration role:** Newer high-performance compression backend with parallelism and advanced framing.
- **Risks:** Behavior varies strongly by zstd version macros; option range validation has many version conditionals; fallback command semantics may differ from library mode.
- **Study notes:** Focus on `drive_compressor` state transitions and frame boundary logic for multi-frame output.

### `sources/base-system/libarchive/libarchive/archive_write_blocksize.3`
- **Purpose:** Man page for block-size tuning APIs.
- **Key symbols/config:** `archive_write_set/get_bytes_per_block`, `archive_write_set/get_bytes_in_last_block`; semantics for `0` and `-1`.
- **Dependencies:** Corresponds directly to fields used in `archive_write.c` client filter buffering.
- **Integration role:** Public contract governing output chunking/padding behavior.
- **Risks:** Doc says getter can return `-1` default, while implementation may normalize negatives in getter path; callers should verify practical behavior by version.
- **Study notes:** Important for understanding why some filters set last block to `1` (disable padding).

### `sources/base-system/libarchive/libarchive/archive_write_data.3`
- **Purpose:** Man page for writing entry payload data (`archive_write_data`, `archive_write_data_block`).
- **Key symbols/config:** `archive_write_data_block` includes offset-based sparse restoration note (primarily `archive_write_disk` support).
- **Dependencies:** Works with `archive_write_header` lifecycle.
- **Integration role:** Defines return-value contract for data writes.
- **Risks:** Explicit bug note: libarchive 3.x may return `0` on success for disk writer, so clients must treat `<0` as failure and `>=0` as success.
- **Study notes:** Keep this compatibility caveat in mind when auditing client code.

### `sources/base-system/libarchive/libarchive/archive_write_disk.3`
- **Purpose:** Man page for extraction-to-filesystem API (`archive_write_disk_*`).
- **Key symbols/config:** extraction flags (`ARCHIVE_EXTRACT_*`), skip-file protection, user/group lookup hooks and standard lookup cache helper.
- **Dependencies:** Tied to `archive_read` entry stream and platform filesystem features (ACL/xattr/flags, secure symlink/path checks).
- **Integration role:** Disk-materialization counterpart to streaming writer APIs.
- **Risks:** Security-sensitive options (`NOABSOLUTEPATHS`, `NODOTDOT`, `SECURE_SYMLINKS`) are opt-in; documented behavioral quirks around directory permission finalization and long-path handling.
- **Study notes:** Treat BUGS section as operational guidance; many extraction surprises are documented there rather than enforced by defaults.

