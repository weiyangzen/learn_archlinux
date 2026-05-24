# Research: sources/base-system/zstd/lib/deprecated/zbuff_decompress.c

Source group: `group-009593-d048523608af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/zstd/lib/deprecated/zbuff.h](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/lib/deprecated/zbuff.h)
- **Purpose**: Public deprecated compatibility header that exposes the old `ZBUFF_*` streaming API while mapping users to current `ZSTD_*Stream*` APIs.
- **Important symbols/config**:
  - `ZBUFF_CCtx`/`ZBUFF_DCtx` are typedef aliases to `ZSTD_CStream`/`ZSTD_DStream`.
  - `ZBUFF_DEPRECATED(message)` wraps exported symbols with compiler-specific deprecation attributes; can be disabled via `ZBUFF_DISABLE_DEPRECATE_WARNINGS`.
  - `ZBUFF_STATIC_LINKING_ONLY` gate exposes experimental/advanced APIs and pulls `ZSTD_STATIC_LINKING_ONLY`.
- **Dependencies**: `stddef.h`, `../zstd.h`; static-only block depends on internal/static zstd parameter types (`ZSTD_parameters`, `ZSTD_customMem`).
- **Integration role**: Contract layer for legacy callers; preserves old names/signatures so old code compiles while runtime behavior is provided by newer streaming implementation.
- **Risks**:
  - Advanced API section is explicitly unstable for dynamic linking.
  - Deprecation macro uses `defined(GNUC)` (not `__GNUC__`) in one branch; may skip intended message-capable attribute path on GCC.
  - Deprecation message for `ZBUFF_compressInit_advanced` points to a decompression function name (`ZSTD_initDStream_usingDict`), likely misleading.
- **Study notes**: This header is the canonical migration map from `ZBUFF_*` to `ZSTD_*`; useful when auditing legacy callers and planning API removal impact.

### [sources/base-system/zstd/lib/deprecated/zbuff_common.c](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/lib/deprecated/zbuff_common.c)
- **Purpose**: Deprecated error-utility bridge implementation.
- **Important symbols/config**:
  - `ZBUFF_isError()` forwards to `ERR_isError`.
  - `ZBUFF_getErrorName()` forwards to `ERR_getErrorName`.
- **Dependencies**: `../common/error_private.h`, `zbuff.h`.
- **Integration role**: Keeps old error-checking surface compatible without duplicating logic.
- **Risks**: Direct dependency on `error_private.h` ties this compatibility layer to zstd internal error ABI/details.
- **Study notes**: Minimal shim file; behavior changes here would mostly track upstream error subsystem changes.

### [sources/base-system/zstd/lib/deprecated/zbuff_compress.c](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/lib/deprecated/zbuff_compress.c)
- **Purpose**: Implements deprecated compression-side `ZBUFF_*` API as wrappers over modern `ZSTD_*` streaming APIs.
- **Important symbols/config**:
  - Creation/free: `ZBUFF_createCCtx`, `ZBUFF_createCCtx_advanced`, `ZBUFF_freeCCtx`.
  - Init paths:
    - `ZBUFF_compressInit` -> `ZSTD_initCStream`.
    - `ZBUFF_compressInitDictionary` resets session, sets level, loads dictionary.
    - `ZBUFF_compressInit_advanced` manually sets pledged size and many `ZSTD_c_*` parameters via `ZSTD_CCtx_setParameter`.
  - Streaming/finalization:
    - `ZBUFF_compressContinue` builds `ZSTD_inBuffer`/`ZSTD_outBuffer` and calls `ZSTD_compressStream`.
    - `ZBUFF_compressFlush` -> `ZSTD_flushStream`.
    - `ZBUFF_compressEnd` -> `ZSTD_endStream`.
  - Helpers: `ZBUFF_recommendedCInSize`, `ZBUFF_recommendedCOutSize`.
- **Dependencies**: `zbuff.h` (with `ZBUFF_STATIC_LINKING_ONLY`), `../common/error_private.h`; relies on many zstd CCtx APIs.
- **Integration role**: Core compatibility adapter for legacy streaming compression callers; preserves old pointer-size in/out semantics (`*srcSizePtr`, `*dstCapacityPtr`).
- **Risks**:
  - Semantic drift risk if legacy frame parameter semantics differ from modern `ZSTD_c_*` flags (notably `noDictIDFlag` mapped into `ZSTD_c_dictIDFlag`).
  - Wrapper returns raw zstd status codes; callers must still obey old retry/flush loop contracts.
  - Advanced path depends on static-linking-only interfaces and may break across zstd upgrades.
- **Study notes**: Good target for migration analysis because behavior is mostly transparent forwarding; compatibility correctness hinges on parameter mapping and loop behavior, not algorithm logic.

### [sources/base-system/zstd/lib/deprecated/zbuff_decompress.c](/home/sansha/Github/learn_archlinux/sources/base-system/zstd/lib/deprecated/zbuff_decompress.c)
- **Purpose**: Implements deprecated decompression-side `ZBUFF_*` API by forwarding to `ZSTD_DStream` APIs.
- **Important symbols/config**:
  - Defines `ZSTD_DISABLE_DEPRECATE_WARNINGS` to suppress warnings for deprecated zstd init function use.
  - Context management: `ZBUFF_createDCtx`, `ZBUFF_createDCtx_advanced`, `ZBUFF_freeDCtx`.
  - Init: `ZBUFF_decompressInit`, `ZBUFF_decompressInitDictionary`.
  - Streaming: `ZBUFF_decompressContinue` adapts pointer-based sizes into `ZSTD_inBuffer`/`ZSTD_outBuffer`, updates consumed/produced lengths.
  - Helpers: `ZBUFF_recommendedDInSize`, `ZBUFF_recommendedDOutSize`.
- **Dependencies**: `../zstd.h`, `zbuff.h` (with `ZBUFF_STATIC_LINKING_ONLY`).
- **Integration role**: Legacy decompression compatibility layer paired with `zbuff.h` declarations and old return-value conventions.
- **Risks**:
  - Continues to rely on deprecated `ZSTD_initDStream_usingDict`; long-term removal upstream would break this shim.
  - Caller misuse risk remains unchanged: partial-consume semantics require retry loops and stateful buffer handling.
- **Study notes**: Very thin adapter; most behavior and edge cases are inherited from `ZSTD_decompressStream`, so deeper debugging should move to core zstd stream implementation.

