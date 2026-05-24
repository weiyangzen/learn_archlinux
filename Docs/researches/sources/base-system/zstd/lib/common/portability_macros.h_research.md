# Research: sources/base-system/zstd/lib/common/portability_macros.h

Source group: `group-009587-e922ca0f5098`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/zstd/lib/common/allocations.h`
- **Purpose:** Thin wrappers around allocator hooks so zstd can use either user-provided allocators or libc allocators.
- **Important symbols/config:** `ZSTD_customMalloc`, `ZSTD_customCalloc`, `ZSTD_customFree`, `ZSTD_customMem` (`customAlloc`, `customFree`, `opaque`).
- **Dependencies:** `zstd_deps.h` (`ZSTD_malloc/calloc/free`, `ZSTD_memset`), `compiler.h` (`MEM_STATIC`), `zstd.h` (custom mem struct).
- **Integration role:** Central allocation indirection used by internal components that need pluggable memory behavior.
- **Risks:** `customCalloc` is implemented as malloc+memset (no overflow-checked `n*s` form); allocator pairing must match (`customAlloc` with `customFree`).
- **Study notes:** Track all callsites using `ZSTD_customMem` to verify lifetime and ownership contracts.

## `sources/base-system/zstd/lib/common/bits.h`
- **Purpose:** Portable bit-manipulation primitives (clz/ctz/highbit/rotates/common-byte count).
- **Important symbols/config:** `ZSTD_countTrailingZeros*`, `ZSTD_countLeadingZeros*`, `ZSTD_NbCommonBytes`, `ZSTD_highbit32`, rotate helpers; compiler/arch branches (`_MSC_VER`, `__GNUC__`, `STATIC_BMI2`).
- **Dependencies:** `mem.h` for `U32/U64`, endianness and word-size checks, `assert`.
- **Integration role:** Shared low-level utility used by entropy readers/writers and decode logic for fast bit math.
- **Risks:** All count-zero functions require non-zero input (`assert(val!=0)`); undefined behavior if callers violate precondition in release builds.
- **Study notes:** Verify where zero can flow into these helpers, especially on corrupted-stream paths.

## `sources/base-system/zstd/lib/common/bitstream.h`
- **Purpose:** Inlined forward-write / reverse-read bitstream core used by FSE/HUF.
- **Important symbols/config:** `BIT_CStream_t`, `BIT_DStream_t`, `BIT_*` APIs, `BIT_DStream_status`, `BIT_mask`, safe vs fast variants, accumulator thresholds.
- **Dependencies:** `mem.h`, `compiler.h`, `debug.h`, `error_private.h`, `bits.h`; optional intrinsics (`immintrin.h`).
- **Integration role:** Fundamental serialization/deserialization layer for entropy coders across compression and decompression paths.
- **Risks:** Fast APIs assume strict preconditions (`nbBits>=1`, clean values, no overflow); reverse-order semantics are easy to misuse; malformed streams can trigger overflow status handling paths.
- **Study notes:** Focus on `BIT_initDStream` end-mark handling and `BIT_reloadDStream` state machine; these govern corruption detection behavior.

## `sources/base-system/zstd/lib/common/compiler.h`
- **Purpose:** Compiler/architecture abstraction macros (inline attrs, branch hints, target attrs, prefetch, sanitizer and alignment helpers).
- **Important symbols/config:** `FORCE_INLINE_TEMPLATE`, `MEM_STATIC`, `LIKELY/UNLIKELY`, `BMI2_TARGET_ATTRIBUTE`, arch feature defines, `ZSTD_FALLTHROUGH`, pointer overflow wrappers.
- **Dependencies:** `portability_macros.h`, std headers conditionally.
- **Integration role:** Cross-cutting platform layer consumed by nearly all common modules.
- **Risks:** Macro-heavy behavior changes by toolchain; sanitizer suppression and pointer-wrapping helpers can hide issues if misapplied.
- **Study notes:** Map which build flags materially alter codegen (`ZSTD_NO_INTRINSICS`, `NO_PREFETCH`, sanitizer toggles).

## `sources/base-system/zstd/lib/common/cpu.h`
- **Purpose:** Runtime x86 CPUID feature detection.
- **Important symbols/config:** `ZSTD_cpuid_t`, `ZSTD_cpuid()`, generated feature checkers (`ZSTD_cpuid_bmi2`, `...avx2`, etc.).
- **Dependencies:** `mem.h`, optional `<intrin.h>`, inline asm branches per compiler/ABI quirks.
- **Integration role:** Enables dynamic dispatch decisions (e.g., BMI2-enabled decode/entropy paths).
- **Risks:** Assembly branches are compiler/ABI-sensitive; incorrect register clobber handling can break PIC or older clang/MSVC combinations.
- **Study notes:** Correlate feature probes with `DYNAMIC_BMI2` callsites in entropy code.

## `sources/base-system/zstd/lib/common/debug.c`
- **Purpose:** Defines global runtime debug level variable when debug tracing is enabled.
- **Important symbols/config:** `int g_debuglevel = DEBUGLEVEL;` compiled out for linux-kernel low-debug case.
- **Dependencies:** `debug.h`.
- **Integration role:** Backing storage for `RAWLOG`/`DEBUGLOG` macros.
- **Risks:** Global mutable state, not thread-safe by design.
- **Study notes:** Useful only when `DEBUGLEVEL>=2`; otherwise tracing macros compile to no-ops.

## `sources/base-system/zstd/lib/common/debug.h`
- **Purpose:** Unified debug/assert/logging macro layer.
- **Important symbols/config:** `DEBUGLEVEL`, `DEBUG_STATIC_ASSERT`, `RAWLOG`, `DEBUGLOG`, `g_debuglevel` extern declaration.
- **Dependencies:** `zstd_deps.h` for assert/stdio hooks depending on level.
- **Integration role:** Used everywhere for compile-time assertions and optional diagnostics.
- **Risks:** Runtime log level is process-global and unsynchronized; debug logging in hot paths can be expensive.
- **Study notes:** Distinguish compile-time `DEBUGLEVEL` from runtime `g_debuglevel` filtering.

## `sources/base-system/zstd/lib/common/entropy_common.c`
- **Purpose:** Shared entropy-layer helpers for FSE/HUF: version/error wrappers, FSE NCount parsing, HUF stats parsing.
- **Important symbols/config:** `FSE_readNCount_body(_bmi2)`, `FSE_readNCount_bmi2`, `HUF_readStats_body(_bmi2)`, workspace-based interfaces, `DYNAMIC_BMI2`.
- **Dependencies:** `mem.h`, `error_private.h`, `fse.h`, `huf.h`, `bits.h`.
- **Integration role:** Header/table decode path used before building decode tables for compressed blocks.
- **Risks:** Complex bitstream parsing with many boundary/corruption checks; malformed input handling must remain exact to avoid overread/logic bugs.
- **Study notes:** Trace `remaining/threshold/charnum` invariants in `FSE_readNCount_body`; this is a key correctness hotspot.

## `sources/base-system/zstd/lib/common/error_private.c`
- **Purpose:** Single translation unit containing internal error string table/mapping.
- **Important symbols/config:** `ERR_getErrorString(ERR_enum)` switch; `ZSTD_STRIP_ERROR_STRINGS` option.
- **Dependencies:** `error_private.h`.
- **Integration role:** Shared stringification backend for public/internal error-name APIs.
- **Risks:** Enum/string mismatch risk if error enum list changes without updating switch.
- **Study notes:** Confirm generated/public `zstd_errors.h` evolution stays in sync.

## `sources/base-system/zstd/lib/common/error_private.h`
- **Purpose:** Internal error-code model, predicates, and return/forward macros with optional debug logging.
- **Important symbols/config:** `ERROR(name)`, `ZSTD_ERROR(name)`, `ERR_isError`, `ERR_getErrorCode`, `RETURN_ERROR_IF`, `FORWARD_IF_ERROR`.
- **Dependencies:** `zstd_errors.h`, `compiler.h`, `debug.h`, `zstd_deps.h`.
- **Integration role:** Canonical internal error plumbing across common/compress/decompress code.
- **Risks:** Macros evaluate arguments in specific ways; misuse can cause side effects or confusing control flow.
- **Study notes:** Follow `size_t`-encoded negative error convention carefully when reading call chains.

## `sources/base-system/zstd/lib/common/fse.h`
- **Purpose:** FSE public API plus static-linking-only internals and many inlined encode/decode primitives.
- **Important symbols/config:** Version macros, `FSE_(C|D)Table` sizing macros, `FSE_readNCount(_bmi2)`, workspace size macros, `FSE_CState_t`, `FSE_DState_t`, inline state transitions.
- **Dependencies:** `zstd_deps.h`, `bitstream.h` (static-only section), `mem.h` via included headers.
- **Integration role:** Core entropy codec interface used directly by zstd and by HUF internals.
- **Risks:** Large header with behavior gated by `FSE_STATIC_LINKING_ONLY`; misuse of static-only APIs can break ABI expectations.
- **Study notes:** Separate “public stable API” from “header-inlined internal mechanics” when documenting.

## `sources/base-system/zstd/lib/common/fse_decompress.c`
- **Purpose:** FSE decode-table construction and block decompression implementation.
- **Important symbols/config:** `FSE_buildDTable_internal`, `FSE_decompress_usingDTable_generic`, `FSE_decompress_wksp_bmi2`, `fastMode`, workspace layout/invariants.
- **Dependencies:** `bitstream.h`, `compiler.h`, `fse.h`, `error_private.h`, `bits.h`, `zstd_deps.h`.
- **Integration role:** Executes actual entropy decode after normalized counts are parsed.
- **Risks:** Tight loops with fast/unsafe decode branches; workspace sizing and table-log validation are critical to memory safety.
- **Study notes:** Inspect `fastMode` condition (symbols >50% probability) and reload cadence for bitstream correctness.

## `sources/base-system/zstd/lib/common/huf.h`
- **Purpose:** Huffman (HUF) API declarations, constants, workspaces, and advanced flags.
- **Important symbols/config:** `HUF_flags_e`, table/workspace bounds, repeat modes, read/build/compress/decompress function families.
- **Dependencies:** `zstd_deps.h`, `mem.h`, `fse.h`.
- **Integration role:** Public/internal contract for Huffman coding used by literals compression/decompression in zstd.
- **Risks:** Many size macros and flags; incorrect workspace sizing or flag combinations can cause failures/perf regressions.
- **Study notes:** Track `HUF_flags_disableFast/disableAsm/bmi2` to understand runtime decoder selection.

## `sources/base-system/zstd/lib/common/mem.h`
- **Purpose:** Portable type definitions plus unaligned memory access, endian conversion, byteswap utilities.
- **Important symbols/config:** `U8/U16/U32/U64` types, `MEM_FORCE_MEMORY_ACCESS` modes, read/write LE/BE APIs, `MEM_isLittleEndian`, `MEM_swap*`.
- **Dependencies:** `compiler.h`, `debug.h`, `zstd_deps.h`, compiler intrinsics headers.
- **Integration role:** Foundational memory primitive layer used virtually everywhere.
- **Risks:** Performance/safety tradeoff via `MEM_FORCE_MEMORY_ACCESS` (mode 2 violates strict aliasing/alignment assumptions).
- **Study notes:** For target-porting, validate chosen access mode and endianness detection path first.

## `sources/base-system/zstd/lib/common/pool.c`
- **Purpose:** Thread pool implementation with MT and single-thread fallback modes.
- **Important symbols/config:** `POOL_ctx`, circular queue state, worker loop, `POOL_add/tryAdd/joinJobs/resize`, `ZSTD_MULTITHREAD` split.
- **Dependencies:** `allocations.h`, `pool.h`, `threading.h`, `zstd_deps.h`, `debug.h`.
- **Integration role:** Concurrency backend for multithreaded zstd operations.
- **Risks:** Concurrency correctness around shutdown/resizing/queue-full conditions; global singleton fallback when MT disabled may hide misuse.
- **Study notes:** Review queue semantics for `queueSize==0` special behavior and `threadLimit` throttling.

## `sources/base-system/zstd/lib/common/pool.h`
- **Purpose:** Public/internal interface for thread pool operations.
- **Important symbols/config:** `POOL_create(_advanced)`, `POOL_add/tryAdd`, `POOL_resize`, `POOL_joinJobs`, `POOL_function`.
- **Dependencies:** `zstd_deps.h`, `zstd.h` (`ZSTD_customMem`).
- **Integration role:** API boundary used by higher-level multithreaded compressors.
- **Risks:** Caller must guarantee `opaque` lifetime until async execution completes.
- **Study notes:** Pair with `pool.c` to understand blocking vs non-blocking enqueue behavior.

## `sources/base-system/zstd/lib/common/portability_macros.h`
- **Purpose:** Pure macro-only portability and feature-detection layer shared by C and ASM.
- **Important symbols/config:** `__has_*` compatibility, sanitizer detection, `STATIC_BMI2`, `DYNAMIC_BMI2`, `ZSTD_ASM_SUPPORTED`, `ZSTD_ENABLE_ASM_X86_64_BMI2`, deterministic-build macro.
- **Dependencies:** Minimal; optional `<cet.h>`.
- **Integration role:** Drives compile-time feature matrix and dispatch/assembly availability across the project.
- **Risks:** Mis-detection directly affects correctness/performance paths (e.g., assembly enabled under unsupported toolchains).
- **Study notes:** Good entry point for understanding why some optimized codepaths are compiled in/out.

## `sources/base-system/zstd/lib/common/threading.c`
- **Purpose:** pthread abstraction implementations where macro wrappers are insufficient (Windows wrappers, debug POSIX alloc wrappers).
- **Important symbols/config:** Windows `ZSTD_pthread_create/join`; debug POSIX `*_init/destroy` using heap-allocated mutex/cond objects.
- **Dependencies:** `threading.h`, OS headers, `zstd_deps.h` (malloc/free in debug POSIX branch).
- **Integration role:** Underpins thread primitives used by `pool.c`.
- **Risks:** Thread-start synchronization on Windows is subtle; debug POSIX wrapper changes object ownership/lifetime semantics.
- **Study notes:** Confirm branch compiled in your build (`ZSTD_MULTITHREAD`, `_WIN32`, `DEBUGLEVEL`).

## `sources/base-system/zstd/lib/common/threading.h`
- **Purpose:** Cross-platform threading abstraction macros/types.
- **Important symbols/config:** Windows CRITICAL_SECTION/CONDITION_VARIABLE mapping; POSIX direct or debug-pointer mode; no-MT stubs.
- **Dependencies:** `debug.h`, plus platform thread headers conditionally.
- **Integration role:** Common thread API consumed by pool and MT code without direct platform ifdefs.
- **Risks:** Macro-based API can hide type differences across modes (especially debug POSIX pointer indirection).
- **Study notes:** Keep mode-specific behavior in mind when debugging deadlocks or init/destroy misuse.

## `sources/base-system/zstd/lib/common/xxhash.c`
- **Purpose:** Instantiates xxhash implementation by defining `XXH_IMPLEMENTATION`.
- **Important symbols/config:** `XXH_STATIC_LINKING_ONLY`, `XXH_IMPLEMENTATION`.
- **Dependencies:** `xxhash.h`.
- **Integration role:** Brings hashing symbols into zstd build (checksums, dictionary/internal hashes).
- **Risks:** Build/link behavior depends on single-definition discipline for `XXH_IMPLEMENTATION`.
- **Study notes:** If duplicate symbol issues appear, check other translation units for conflicting xxhash implementation defines.

## `sources/base-system/zstd/lib/common/zstd_common.c`
- **Purpose:** Common exported zstd functions: version and error API shims, deterministic-build query.
- **Important symbols/config:** `ZSTD_versionNumber/String`, `ZSTD_isError`, `ZSTD_getErrorName/Code/String`, `ZSTD_isDeterministicBuild`.
- **Dependencies:** `error_private.h`, `zstd_internal.h`.
- **Integration role:** Public API glue layer linking private error machinery to external callers.
- **Risks:** Minimal logic, but API consistency depends on private error enum/string maintenance.
- **Study notes:** Useful anchor file when tracing externally visible ABI functions.

## `sources/base-system/zstd/lib/common/zstd_deps.h`
- **Purpose:** Central libc dependency abstraction to allow replacement in libc-less environments.
- **Important symbols/config:** `ZSTD_memcpy/memmove/memset`, optional malloc/assert/io/stdint blocks gated by `ZSTD_DEPS_NEED_*`.
- **Dependencies:** Standard C headers conditionally.
- **Integration role:** Dependency-injection seam used by nearly all low-level modules.
- **Risks:** Custom replacements must preserve semantics; subtle compiler builtin differences can affect behavior/perf.
- **Study notes:** Map which modules define which `ZSTD_DEPS_NEED_*` flags before including this header.

## `sources/base-system/zstd/lib/common/zstd_internal.h`
- **Purpose:** Shared internal definitions/constants/helpers for compression, decompression, and dict builder.
- **Important symbols/config:** common constants (`MaxML`, `LL_bits`, defaults), copy/wildcopy helpers, block/sequence declarations, `ZSTD_cpuSupportsBmi2`.
- **Dependencies:** `compiler.h`, `cpu.h`, `mem.h`, `debug.h`, `error_private.h`, `zstd.h`, `fse.h`, `huf.h`, `xxhash.h`, optional `zstd_trace.h`.
- **Integration role:** Core internal contract layer tying together common primitives and codec-specific modules.
- **Risks:** Highly central header; small macro/constant changes can ripple broadly and regress correctness/performance.
- **Study notes:** Prioritize understanding `ZSTD_wildcopy` overlap modes and entropy default tables when studying block codec behavior.

## `sources/base-system/zstd/lib/common/zstd_trace.h`
- **Purpose:** Optional weak-symbol tracing interface for begin/end compression/decompression hooks.
- **Important symbols/config:** `ZSTD_TRACE`, `ZSTD_HAVE_WEAK_SYMBOLS`, `ZSTD_Trace` struct, `ZSTD_trace_*` weak hook declarations.
- **Dependencies:** `<stddef.h>` and platform macro checks.
- **Integration role:** Non-invasive observability hook point without hard dependency on tracing runtime.
- **Risks:** ABI stability of `ZSTD_Trace` beyond `version` field is explicitly not guaranteed across versions.
- **Study notes:** Only active on supported ELF/GNU-style weak-symbol platforms unless forced; check `ZSTD_TRACE` value in build.

