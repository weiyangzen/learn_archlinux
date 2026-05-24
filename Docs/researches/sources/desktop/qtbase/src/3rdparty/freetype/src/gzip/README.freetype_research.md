# Research: sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/README.freetype

Source group: `group-013928-3ba3055113eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/README.freetype`
- **Purpose:** Documents the vendored zlib component used by FreeType’s gzip module (`ftgzip`), pinned here to zlib **1.3**.
- **Important configuration/process:** FreeType keeps upstream zlib files used by `ftgzip.c`, renames `zconf.h` to `ftzconf.h`, then applies local patches.
- **Dependencies/integration role:** Serves as provenance + maintenance contract for the embedded zlib copy in Qt’s bundled FreeType.
- **Risks:** Version drift from upstream zlib security/perf fixes if patching/updating cadence lags.
- **Study notes:** Start here before auditing behavior differences; it defines exactly how local zlib sources diverge.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/adler32.c`
- **Purpose:** Implements Adler-32 checksum (`adler32_z`, `adler32`) used by zlib/inflate paths.
- **Important symbols/config:**
  - `BASE` (65521), `NMAX` block size bound for overflow-safe batching.
  - `NO_DIVIDE` path replaces `% BASE` with shift/add reductions.
  - `Z_FREETYPE` excludes combine APIs (`adler32_combine*`).
- **Dependencies:** `zutil.h` types/macros (`uLong`, `z_off64_t`, `ZEXPORT`, `Z_NULL`).
- **Integration role:** Used by inflate for zlib-stream integrity checks (non-gzip wrapper checks).
- **Risks:** Macro-heavy arithmetic is performance-tuned and easy to regress if refactored.
- **Study notes:** Verify compile flags (`Z_FREETYPE`, `NO_DIVIDE`) before comparing to upstream behavior.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/crc32.c`
- **Purpose:** CRC-32 implementation for gzip headers/trailers and general CRC APIs.
- **Important symbols/config:**
  - Polynomial `POLY = 0xedb88320`.
  - Tunables `N` (braid count, default 5) and `W` (word size 4/8, arch-dependent).
  - Optional `ARMCRC32` fast path (AArch64 CRC instructions).
  - `DYNAMIC_CRC_TABLE` runtime table generation with `once()` init logic.
  - `Z_FREETYPE` excludes combine/get-table public helpers.
- **Dependencies:** `zutil.h`; optional generated `crc32.h`; compiler/arch feature macros.
- **Integration role:** Inflate uses CRC checks for gzip mode and header validation.
- **Risks:** Thread-safety caveat when `DYNAMIC_CRC_TABLE` + no atomics; platform-specific paths can diverge in performance/behavior if misconfigured.
- **Study notes:** Confirm whether build uses static tables vs dynamic tables; this affects startup and threading expectations.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/ftgzip.c`
- **Purpose:** FreeType gzip stream adapter and one-shot uncompress helper (`FT_Stream_OpenGzip`, `FT_Gzip_Uncompress`).
- **Important symbols/config:**
  - Feature gates: `FT_CONFIG_OPTION_USE_ZLIB`, `FT_CONFIG_OPTION_SYSTEM_ZLIB`.
  - Embedded-zlib mode sets `ZEXTERN static`, `Z_FREETYPE`, `Z_SOLO`, `HAVE_MEMCPY`, and includes zlib `.c` files directly.
  - Custom alloc/free hooks (`ft_gzip_alloc`, `ft_gzip_free`) route zlib memory through FreeType allocators.
  - Gzip header parsing via `ft_gzip_check_header`; stream buffering via `FT_GZIP_BUFFER_SIZE` (4096).
- **Dependencies:** FreeType stream/memory/error APIs + zlib inflate APIs.
- **Integration role:** Bridges FreeType `FT_Stream` abstraction to gzip-compressed font resources (notably compressed PCF files).
- **Risks:**
  - Random access is expensive: backward seek resets and re-inflates from start.
  - Relies on gzip ISIZE trailer for uncompressed-size heuristic; may be absent/invalid.
  - Large compressed inputs stream-decompress incrementally; error mapping collapses multiple zlib failures into FreeType stream/table errors.
- **Study notes:** Key integration seam is `FT_Stream_OpenGzip`; audit both in-memory small-file fast path (<40 KiB) and streaming path.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/ftzconf.h`
- **Purpose:** Localized zlib configuration header (`zconf.h` clone renamed to avoid include collisions).
- **Important symbols/config:**
  - `Z_PREFIX` remapping table for symbols/types.
  - Platform/compiler detection (`WIN32`, `SYS16BIT`, `STDC`, large-file macros).
  - Core ABI typedefs (`z_size_t`, `z_off_t`, `z_off64_t`, `z_crc_t`) and export macros (`ZEXTERN`, `ZEXPORT`).
  - Compression limits (`MAX_WBITS`, `MAX_MEM_LEVEL` defaults).
- **Dependencies:** Standard headers conditionally included; consumed by `zlib.h` and all zlib sources.
- **Integration role:** Ensures embedded zlib compiles in FreeType namespace/config context without leaking/conflicting system headers.
- **Risks:** Any local divergence from upstream `zconf.h` can cause subtle ABI/portability issues.
- **Study notes:** Compare against upstream when diagnosing platform-specific compile/runtime issues.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/gzguts.h`
- **Purpose:** Internal zlib header for `gz*` file APIs (state, platform shims, prototypes).
- **Important symbols/config:**
  - `gz_state` structure (buffers, mode, seek/error state, embedded `z_stream`).
  - `GZBUFSIZE` default 8192; mode constants (`GZ_READ`, `GZ_WRITE`, etc.).
  - Portability wrappers (`open/read/write` mappings, snprintf/vsnprintf compatibility).
- **Dependencies:** `zlib.h`, stdio/fcntl/io headers, platform macros.
- **Integration role:** Primarily supports zlib’s `gz*` subsystem; not central to `ftgzip.c` inflate-only path.
- **Risks:** Platform-conditional code is broad and historically compatibility-driven; easy source of edge-case behavior on unusual toolchains.
- **Study notes:** Lower priority for FreeType gzip stream analysis unless `gz*` APIs are enabled/used elsewhere.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/inffast.c`
- **Purpose:** Hot-path deflate block decoder (`inflate_fast`) used when input/output buffers are sufficiently large.
- **Important symbols/config:**
  - Entry assumptions: `avail_in >= 6`, `avail_out >= 258`, `state->mode == LEN`.
  - Uses prebuilt tables (`lencode`, `distcode`) and optional strict distance checks (`INFLATE_STRICT`).
  - Handles window/back-reference copy logic with optimized unrolled loops.
- **Dependencies:** `zutil.h`, `inftrees.h`, `inflate.h`, `inffast.h`.
- **Integration role:** Performance-critical inner loop called from `inflate.c`.
- **Risks:** Extremely branch/macro sensitive; correctness bugs here manifest as corruption or invalid-distance failures.
- **Study notes:** Keep in sync with `inflate_state` invariants from `inflate.c`; assumptions are explicit and mandatory.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/inffast.h`
- **Purpose:** Internal declaration for `inflate_fast`.
- **Important symbols/config:** `static void ZLIB_INTERNAL inflate_fast(z_streamp, unsigned)`.
- **Dependencies:** Requires zlib internal types/macros.
- **Integration role:** Private linkage boundary between `inflate.c` and fast decoder.
- **Risks:** Header is intentionally non-public; external use would be unstable.
- **Study notes:** Minimal file; value is documenting internal-only API boundary.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/inffixed.h`
- **Purpose:** Generated static Huffman decode tables (`lenfix`, `distfix`) for fixed deflate blocks.
- **Important symbols/config:** `code` arrays sized 512 and 32.
- **Dependencies:** `code` struct from `inftrees.h`; included by `inflate.c` when not using `BUILDFIXED`.
- **Integration role:** Avoids runtime table generation cost and complexity for fixed blocks.
- **Risks:** Must match generator logic; manual edits are unsafe.
- **Study notes:** Treat as generated artifact; verify provenance via `MAKEFIXED` path in `inflate.c`.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/inflate.c`
- **Purpose:** Core zlib decompression state machine (`inflate`, init/reset/end, and optional auxiliary APIs).
- **Important symbols/config:**
  - `inflateStateCheck`, `inflateInit2_`, `inflateReset*`, `inflate`, `inflateEnd`.
  - State machine modes from `inflate.h` (header parse, block decode, trailer check).
  - Optional gzip handling under `GUNZIP`; checksum via `adler32`/`crc32`.
  - `Z_FREETYPE` strips many auxiliary APIs (dictionary/header/sync/combine helpers).
- **Dependencies:** `zutil.h`, `inftrees.h`, `inflate.h`, `inffast.h`, optionally `inffixed.h`.
- **Integration role:** Functional core used by `ftgzip.c` via `inflateInit2`/`inflate`/`inflateEnd`.
- **Risks:** Complex incremental state transitions; subtle bugs can appear on partial-buffer streaming, dictionary flows, or malformed inputs.
- **Study notes:** Follow macro flow (`LOAD/RESTORE/NEEDBITS`) and `inf_leave` update path to understand progress/return semantics.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/inflate.h`
- **Purpose:** Internal inflate state/type definitions.
- **Important symbols/config:**
  - `inflate_mode` enum defining all parser/decoder states.
  - `struct inflate_state` (~7 KiB + optional 32 KiB window), includes tables, sliding window, bit accumulator, and checks.
  - `GUNZIP` enabled unless `NO_GZIP` set.
- **Dependencies:** zlib internal types (`z_streamp`, `gz_headerp`, `code`, `ENOUGH`).
- **Integration role:** Shared contract between `inflate.c` and helper modules (`inffast.c`, `inftrees.c`).
- **Risks:** Structural/layout changes can break assumptions in optimized code paths.
- **Study notes:** Useful anchor for understanding memory footprint and mode transitions.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/inftrees.c`
- **Purpose:** Builds canonical Huffman decode tables for dynamic/fixed code paths (`inflate_table`).
- **Important symbols/config:**
  - `MAXBITS` 15, `codetype` handling (`CODES`, `LENS`, `DISTS`).
  - Base/extra arrays (`lbase/lext`, `dbase/dext`) for deflate length/distance decoding.
  - Validates oversubscribed/incomplete trees; returns `-1` invalid or `+1` insufficient table space.
- **Dependencies:** `zutil.h`, `inftrees.h`.
- **Integration role:** Called by `inflate.c` for dynamic block setup and optional fixed table generation.
- **Risks:** Table-size assumptions tied to `ENOUGH_*`; changing root bits without updating constants can overflow table space.
- **Study notes:** This is the correctness-critical bridge from code lengths to executable decode tables.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/inftrees.h`
- **Purpose:** Internal Huffman table definitions and `inflate_table` prototype.
- **Important symbols/config:**
  - `code` entry layout (`op`, `bits`, `val`).
  - Table capacity constants: `ENOUGH_LENS` 852, `ENOUGH_DISTS` 592, `ENOUGH` 1444.
  - `codetype` enum.
- **Dependencies:** zlib internal macros/types (`FAR`, `ZLIB_INTERNAL`).
- **Integration role:** Defines decode-table ABI consumed across inflate modules.
- **Risks:** Constants are derived from root-table sizing assumptions; unsafe to tweak independently.
- **Study notes:** Keep comments on `ENOUGH_*` with any root-bit changes in `inflate.c`.

---

## FILE: `sources/desktop/qtbase/src/3rdparty/freetype/src/gzip/rules.mk`
- **Purpose:** Build rules for FreeType gzip module within Qt’s third-party FreeType.
- **Important symbols/config:**
  - `GZIP_DIR`, `GZIP_COMPILE`, `GZIP_DRV_SRC`, `GZIP_DRV_OBJ`.
  - `SYSTEM_ZLIB` conditional: if unset, `ftgzip.c` depends on vendored zlib sources/headers.
  - Registers object into both single and multi build lists (`DRV_OBJS_S`, `DRV_OBJS_M`).
- **Dependencies:** FreeType build variables (`SRC_DIR`, `OBJ_DIR`, `FT_CFLAGS`, `FREETYPE_H`, etc.).
- **Integration role:** Governs whether gzip support is linked against system zlib or embedded patched zlib.
- **Risks:** Misconfigured `SYSTEM_ZLIB` or include paths can cause mixed-header ABI conflicts.
- **Study notes:** This file is the build-time switchboard for the entire gzip integration strategy.

