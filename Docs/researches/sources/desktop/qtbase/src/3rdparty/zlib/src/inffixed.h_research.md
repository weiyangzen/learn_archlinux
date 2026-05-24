# Research: sources/desktop/qtbase/src/3rdparty/zlib/src/inffixed.h

Source group: `group-014088-22fe66960574`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/zlib/src/gzread.c`
- **Purpose:** Implements gzip-file read path (`gzread`, `gzfread`, `gzgetc`, `gzgets`, `gzungetc`, `gzdirect`, `gzclose_r`) with transparent auto-detect (gzip vs raw copy), buffering, and optional non-blocking FD behavior.
- **Important symbols/configuration:** `gz_load`, `gz_avail`, `gz_look`, `gz_decomp`, `gz_fetch`, `gz_skip`, `gz_read`; state machine via `state->how` (`LOOK/COPY/GZIP`), flags `state->again`, `state->junk`, `state->direct`, `state->skip`, `state->past`.
- **Dependencies:** `gzguts.h`, low-level `read()`, `inflateInit2/inflate/inflateReset/inflateEnd`, `gz_error()`, `zstrerror()`, libc `memcpy/memchr/malloc/free`.
- **Integration role:** Core reader backend for zlib’s `gz*` API; bridges file descriptors to inflater and handles concatenated gzip members and transparent passthrough.
- **Risks:** Non-blocking semantics are subtle (`EAGAIN/EWOULDBLOCK` can produce deferred errors); `gzungetc` limited by internal buffer; EOF vs “stalled” distinction can surprise callers; deferred errors after partial successful reads.
- **Study notes:** Trace `gz_look -> gz_fetch -> gz_read` first; then inspect how `state->err` and `state->again` gate API returns.

## `sources/desktop/qtbase/src/3rdparty/zlib/src/gzwrite.c`
- **Purpose:** Implements gzip-file write path (`gzwrite`, `gzfwrite`, `gzputc`, `gzputs`, `gzprintf/gzvprintf`, `gzflush`, `gzsetparams`, `gzclose_w`) for compressed or direct output.
- **Important symbols/configuration:** `gz_init`, `gz_comp`, `gz_zero`, `gz_write`, `gz_vacate`; write state flags `state->direct`, `state->reset`, `state->again`, `state->skip`.
- **Dependencies:** `gzguts.h`, low-level `write()`, `deflateInit2/deflate/deflateReset/deflateEnd/deflateParams`, optional `vsnprintf/vsprintf` compile-time paths.
- **Integration role:** Producer-side counterpart to `gzread.c`; converts stream writes and formatted output into gzip members, including seek-forward zero fill behavior.
- **Risks:** Non-blocking writes can partially consume input and require retry handling; `gzprintf` behavior depends on `NO_vsnprintf`/`ZLIB_INSECURE`; flush/reset transitions can be misused by callers expecting stronger durability guarantees.
- **Study notes:** Follow `gz_write` split (small buffered vs large direct); then inspect `gz_comp`’s `Z_FINISH` + `state->reset` handling for multi-member output.

## `sources/desktop/qtbase/src/3rdparty/zlib/src/infback.c`
- **Purpose:** Callback-based inflate API (`inflateBackInit_`, `inflateBack`, `inflateBackEnd`) using caller-provided input/output callbacks and caller-supplied window.
- **Important symbols/configuration:** Macros `PULL`, `PULLBYTE`, `NEEDBITS`, `ROOM`, `LOAD/RESTORE`; state machine modes (`TYPE`, `STORED`, `TABLE`, `LEN`, `BAD`, `DONE`).
- **Dependencies:** `zutil.h`, `inftrees.h`, `inflate.h`, `inffast.h`; `inflate_table`, `inflate_fixed`, `inflate_fast`.
- **Integration role:** Alternative inflate interface for streaming frameworks (e.g., custom I/O loops) without standard `next_in/next_out` pumping.
- **Risks:** Callback contracts are strict (buffer lifetime and failure signaling); returns `Z_BUF_ERROR` for both input/output callback failures, so caller must disambiguate via `strm->next_in == Z_NULL`.
- **Study notes:** Compare with `inflate.c` to understand shared decode logic vs differing I/O model.

## `sources/desktop/qtbase/src/3rdparty/zlib/src/inffast.c`
- **Purpose:** Hot-path decoder `inflate_fast()` for literal/length/distance decoding when enough input/output is available.
- **Important symbols/configuration:** Entry assumptions (`avail_in >= 6`, `avail_out >= 258`, `state->bits < 8`); table pointers `lcode/dcode`; optional strict checks under `INFLATE_STRICT`.
- **Dependencies:** `inflate.h` state layout, tables from `inftrees.c`, optional tracing macros from `zutil.h`.
- **Integration role:** Performance-critical inner loop called by `inflate.c` and `infback.c`; responsible for majority of decompression CPU time.
- **Risks:** Bit-buffer arithmetic and back-reference copy logic are correctness-critical; compile-time flags (`INFLATE_ALLOW_INVALID_DISTANCE_TOOFAR_ARRR`) alter invalid-distance behavior.
- **Study notes:** Read with `inflate.c` call sites to understand when control falls back from fast to regular state machine.

## `sources/desktop/qtbase/src/3rdparty/zlib/src/inffast.h`
- **Purpose:** Internal declaration of `inflate_fast`.
- **Important symbols/configuration:** `void ZLIB_INTERNAL inflate_fast(z_streamp strm, unsigned start);`
- **Dependencies:** Requires internal zlib types (`z_streamp`) and linkage macro definitions.
- **Integration role:** Shared interface between core inflate implementations and optional asm replacements.
- **Risks:** Internal-only header; ABI/layout assumptions can change.
- **Study notes:** Treat as implementation-private, not public API.

## `sources/desktop/qtbase/src/3rdparty/zlib/src/inffixed.h`
- **Purpose:** Generated fixed Huffman decode tables (`lenfix`, `distfix`) used by inflate fixed-block mode.
- **Important symbols/configuration:** `static const code lenfix[512]`, `distfix[32]`; values encode op/bits/val decoding tuples.
- **Dependencies:** `code` struct from `inftrees.h`; included by `inftrees.c` when not building tables at runtime.
- **Integration role:** Avoids runtime fixed-table generation; trades code size/data size for startup simplicity.
- **Risks:** Must match generator logic and expected table sizes; manual edits are unsafe.
- **Study notes:** Verify against `MAKEFIXED` generator path in `inftrees.c` if debugging mismatch.

## `sources/desktop/qtbase/src/3rdparty/zlib/src/inflate.c`
- **Purpose:** Main inflate engine and public decompression control API (`inflate*` family, sync, copy, dictionary, validation helpers).
- **Important symbols/configuration:** `inflateStateCheck`, `inflateReset*`, `inflateInit*`, `inflate`, `inflateEnd`, `inflateSync`, `inflateSetDictionary`, `inflateGetHeader`; large state machine over `inflate_mode`.
- **Dependencies:** `inflate.h` state definition, `inftrees.h` table builders, `inffast.h`, checksum functions (`adler32`, `crc32` when `GUNZIP`).
- **Integration role:** Central decompression implementation for zlib and gzip streams; orchestrates buffering, header parsing, Huffman decode, checks/trailer validation, and window maintenance.
- **Risks:** Complex mode transitions and compile-time feature branches (`GUNZIP`, strict/leniency flags) can cause subtle regressions; `inflateSync` behavior depends on bit-buffer state and stream framing.
- **Study notes:** Best entry path: `inflateInit2_` -> `inflateReset2` -> `inflate`; then focus on `HEAD/TYPE/LEN/MATCH/CHECK` phases and `inf_leave` bookkeeping.

## `sources/desktop/qtbase/src/3rdparty/zlib/src/inflate.h`
- **Purpose:** Internal inflate state/type definitions.
- **Important symbols/configuration:** `inflate_mode` enum; `struct inflate_state` fields for header parsing, window, bit accumulator, dynamic tables, and diagnostics (`sane`, `back`, `was`); `NO_GZIP` toggles `GUNZIP`.
- **Dependencies:** Internal `code` type (`inftrees.h`), public `gz_headerp` and stream types.
- **Integration role:** Contract between `inflate.c`, `inffast.c`, `inftrees.c`, and `infback.c`.
- **Risks:** Structure layout changes affect all internal modules; not stable for applications.
- **Study notes:** Keep this open while reading `inflate.c`/`inffast.c`; most variables map directly to fields here.

## `sources/desktop/qtbase/src/3rdparty/zlib/src/inftrees.c`
- **Purpose:** Builds canonical Huffman decode tables (`inflate_table`) and provides fixed-table setup (`inflate_fixed`).
- **Important symbols/configuration:** `inflate_table` with `codetype` (`CODES/LENS/DISTS`), limits `MAXBITS`, constants `ENOUGH_*`; optional `BUILDFIXED`/`MAKEFIXED` paths and one-time init (`z_once`).
- **Dependencies:** `inftrees.h`, `inflate.h`, `zutil.h`; optionally includes generated `inffixed.h`.
- **Integration role:** Shared table-construction backend for dynamic/fixed block decoding in inflate engines.
- **Risks:** ENOUGH bounds are tightly coupled to root bits in callers; mismatch can overflow table workspace or reject valid streams.
- **Study notes:** Understand canonical-code construction and sub-table expansion; this is key for decode correctness/perf tradeoffs.

## `sources/desktop/qtbase/src/3rdparty/zlib/src/inftrees.h`
- **Purpose:** Internal decode-table type/limits declarations for inflate.
- **Important symbols/configuration:** `code` struct (`op/bits/val`), op semantic map, `ENOUGH_LENS`, `ENOUGH_DISTS`, `ENOUGH`, `codetype`, prototypes for `inflate_table` and `inflate_fixed`.
- **Dependencies:** Used by inflate modules and table builder.
- **Integration role:** Defines compact dispatch format consumed in tight decode loops.
- **Risks:** Constants must remain synchronized with `inflate_table` root-bit choices in `inflate.c`/`infback.c`.
- **Study notes:** Op-bit interpretation comments are essential for reading `inffast.c`.

## `sources/desktop/qtbase/src/3rdparty/zlib/src/trees.c`
- **Purpose:** Deflate-side Huffman tree construction, block decisioning, and bitstream emission (`_tr_*` internals).
- **Important symbols/configuration:** `_tr_init`, `_tr_tally`, `_tr_flush_block`, `_tr_stored_block`, `_tr_align`; helpers `build_tree`, `gen_bitlen`, `gen_codes`, `scan_tree`, `send_tree`; constants like `REP_3_6`, `REPZ_11_138`.
- **Dependencies:** `deflate.h`, optional generated `trees.h`, compile flags (`GEN_TREES_H`, `FORCE_STATIC`, `FORCE_STORED`, `ZLIB_DEBUG`).
- **Integration role:** Core entropy-coding backend used by deflate compressor to choose stored/static/dynamic blocks and emit corresponding headers/data.
- **Risks:** Heuristic choice among stored/static/dynamic affects ratio/perf; bit-length overflow correction logic is delicate; many compile-time branches alter behavior.
- **Study notes:** Follow lifecycle: `_tr_init` -> repeated `_tr_tally` -> `_tr_flush_block`; compare emitted forms for strategy tuning.

## `sources/desktop/qtbase/src/3rdparty/zlib/src/trees.h`
- **Purpose:** Auto-generated static encoding tables/mappings for deflate (`static_ltree`, `static_dtree`, `_dist_code`, `_length_code`, `base_*`).
- **Important symbols/configuration:** Precomputed canonical static trees and code lookup maps used to avoid runtime rebuild.
- **Dependencies:** Included by `trees.c` when not generating tables dynamically.
- **Integration role:** Compression-side equivalent of precomputed decode tables.
- **Risks:** Regeneration mismatch can silently corrupt output format compatibility.
- **Study notes:** Treat as generated artifact; investigate generator path (`GEN_TREES_H` in `trees.c`) when verifying diffs.

## `sources/desktop/qtbase/src/3rdparty/zlib/src/uncompr.c`
- **Purpose:** Convenience one-shot memory decompression wrappers (`uncompress*`, `uncompress2*`) around streaming inflate.
- **Important symbols/configuration:** `uncompress2_z` core loop chunks `z_size_t` into `uInt` (`max=(uInt)-1`) for portability; maps `Z_NEED_DICT` and certain `Z_BUF_ERROR` cases to `Z_DATA_ERROR`.
- **Dependencies:** Public `zlib.h`; uses `inflateInit`, `inflate`, `inflateEnd`.
- **Integration role:** Simple API for callers with full input/output buffers; avoids manual stream setup.
- **Risks:** Caller must provision destination size; cannot recover dictionary-required streams via this API path.
- **Study notes:** Good reference for minimal correct use of streaming inflate in chunked loops.

## `sources/desktop/qtbase/src/3rdparty/zlib/src/zconf.h`
- **Purpose:** Master build/config header defining platform macros, types, symbol visibility, large-file behavior, and optional symbol prefixing.
- **Important symbols/configuration:** Qt-specific `#define Z_PREFIX` (and large symbol remap table) to avoid clashes with system zlib; type defs (`z_size_t`, `z_off_t`, `z_off64_t`), calling conventions (`ZEXPORT`, `ZEXPORTVA`), feature toggles (`Z_SOLO`, `ZLIB_DLL`, `Z_HAVE_UNISTD_H`, large-file macros).
- **Dependencies:** Platform headers (`stddef.h`, `unistd.h`, `stdarg.h`, etc.) and compile definitions.
- **Integration role:** ABI/namespace boundary for all zlib translation units in Qt’s vendored copy.
- **Risks:** Misconfigured macros can break ABI, symbol resolution, or 64-bit file behavior; prefix map must stay consistent across compile/link units.
- **Study notes:** For Qt integration issues, inspect this file first (especially prefixing and platform feature detection).

