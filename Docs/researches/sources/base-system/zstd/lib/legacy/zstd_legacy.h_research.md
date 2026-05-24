# Research: sources/base-system/zstd/lib/legacy/zstd_legacy.h

Source group: `group-009596-68d7a6d6c7a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/lib/legacy/zstd_legacy.h`
- **Purpose:** Compile-time dispatcher for legacy frame support (`v0.1`…`v0.7`), including one-shot decode, frame-size probing, and streaming context routing.
- **Important symbols/config:** `ZSTD_LEGACY_SUPPORT` controls which `zstd_v0x.*` backends are compiled (`<=N` includes versions up to `N`; default becomes `8`, effectively disabling legacy backends). Core entry points: `ZSTD_isLegacy`, `ZSTD_decompressLegacy`, `ZSTD_findFrameSizeInfoLegacy`, `ZSTD_initLegacyStream`, `ZSTD_decompressLegacyStream`.
- **Dependencies:** `../common/mem.h`, `../common/error_private.h`, `../common/zstd_internal.h`, plus per-version legacy headers (`zstd_v01.h`…`zstd_v07.h`).
- **Integration role:** Bridge between modern zstd front-end and version-specific legacy decoders; converts magic number to backend version, then forwards work to matching implementation.
- **Risks/notes:** Streaming support intentionally excludes v1-v3 (`version_unsupported`); null pointer arguments are patched to dummy byte to avoid UB in old code paths; mismatched `ZSTD_LEGACY_SUPPORT` can silently compile out expected legacy handling.

### `sources/base-system/zstd/lib/legacy/zstd_v01.c`
- **Purpose:** Full legacy decoder implementation for zstd `v0.1.x`, including embedded FSE/HUF decoders and block/frame parsing.
- **Important symbols/config:** `ZSTD_magicNumber=0xFD2FB51E` (big-endian read), `BLOCKSIZE=128 KB`, FSE/HUF table-log limits, `dctx_t` state (`LL/ML/Off` tables, streaming `phase/expected`, history base).
- **Dependencies:** `zstd_v01.h`, `../common/compiler.h`, `../common/error_private.h`, libc (`memcpy/memmove/malloc/free`), plus in-file legacy FSE/HUF helpers.
- **Integration role:** Backend for `ZSTD_isLegacy()==1` dispatch from `zstd_legacy.h`; provides both one-shot (`ZSTDv01_decompress`) and streaming (`ZSTDv01_decompressContinue`) decode APIs plus frame-size bound probing.
- **Risks/notes:** `bt_rle` block type is not implemented (returns generic error); many boundary/overlap-sensitive paths (`wildcopy`, sequence copy, dump extensions) are guarded but complex; streaming API is strict about exact chunk size (`srcSize == expected`) and contiguous output assumptions for history reuse.

### `sources/base-system/zstd/lib/legacy/zstd_v01.h`
- **Purpose:** Public legacy API contract for `v0.1.x` decompression.
- **Important symbols/config:** `ZSTDv01_decompress`, `ZSTDv01_isError`, context lifecycle (`create/free/reset`), streaming (`nextSrcSizeToDecompress` / `decompressContinue`), frame sizing (`ZSTDv01_findFrameSizeInfoLegacy`), magic constants (`ZSTDv01_magicNumber`, `ZSTDv01_magicNumberLE`).
- **Dependencies:** Only `<stddef.h>`; implementation lives in `zstd_v01.c`.
- **Integration role:** Included by `zstd_legacy.h` to enable version detection and dispatch for v0.1 frames.
- **Risks/notes:** API documents strict buffer sizing expectations; callers must treat returned `size_t` as either decoded size or encoded error code.

### `sources/base-system/zstd/lib/legacy/zstd_v02.c`
- **Purpose:** Full legacy decoder for zstd `v0.2.x`, with bundled low-level modules (mem, bitstream, error, FSE, HUF) and decode pipeline.
- **Important symbols/config:** `ZSTD_magicNumber=0xFD2FB522` (little-endian read), literals flags (`IS_RAW`, `IS_RLE`), decoder context `ZSTDv02_Dctx_s` with literal buffer and streaming phase machine, multi-algo HUF decode (`4X2/4X4/4X6`) chosen by heuristic timing table.
- **Dependencies:** `zstd_v02.h`, `../common/compiler.h`, `../common/error_private.h`, libc; most entropy/memory primitives are embedded in this TU (amalgamated style).
- **Integration role:** Backend for `ZSTD_isLegacy()==2`; exposes wrappers `ZSTDv02_*` used by legacy dispatch layer and frame-size probing for old archives.
- **Risks/notes:** Very large amalgamated source increases maintenance/audit cost and duplicates primitives found elsewhere; `bt_rle` block decode still unimplemented; header/API mismatch risk exists because `zstd_v02.h` declares `ZSTDv02_decompressDCtx`, but this excerpt only shows static internal `ZSTD_decompressDCtx` plus wrappers for other APIs.

### `sources/base-system/zstd/lib/legacy/zstd_v02.h`
- **Purpose:** Public API header for `v0.2.x` legacy decompression.
- **Important symbols/config:** One-shot decode, error test, legacy frame size info, context lifecycle, streaming interfaces, `ZSTDv02_magicNumber`.
- **Dependencies:** `<stddef.h>` only.
- **Integration role:** Consumed by `zstd_legacy.h` and external callers needing direct v0.2 decode support.
- **Risks/notes:** Comment typo references `ZSTDv01_isError` in v0.2 docs; declared `ZSTDv02_decompressDCtx` should be verified against implementation/export set during linkage.

