# Research: sources/base-system/zstd/lib/common/xxhash.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/zstd/lib/common/xxhash.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/zstd/lib/common/xxhash.h/chunk-94c9909d5fd8-00001-of-00002_research.md` |
| 2 | 262144-262488 | `Docs/researches/chunks/sources/base-system/zstd/lib/common/xxhash.h/chunk-94c9909d5fd8-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-94c9909d5fd8-00001-of-00002`

## `sources/base-system/zstd/lib/common/xxhash.h` (chunk `94c9909d5fd8-00001-of-00002`)

### Purpose
Vendored `xxHash` public header + implementation-in-header body, adapted for Zstandard.  
It exposes hash APIs (XXH32/XXH64/XXH3/XXH128), streaming state APIs, canonical endian conversion helpers, and architecture-tuned fast paths.

### Important symbols / configuration
- **Zstd local adaptations**
  - `XXH_NO_XXH3` is force-defined unless already set (disables XXH3 family by default in this tree).
  - `XXH_NAMESPACE` defaults to `ZSTD_` (symbol prefixing to avoid collisions).
- **Build/API mode switches**
  - `XXH_INLINE_ALL`, `XXH_PRIVATE_API`, `XXH_STATIC_LINKING_ONLY`, `XXH_IMPLEMENTATION`.
  - `XXH_NO_STREAM`, `XXH_NO_LONG_LONG`, `XXH_NO_STDLIB`.
- **Perf/portability tuning**
  - `XXH_FORCE_MEMORY_ACCESS`, `XXH_SIZE_OPT`, `XXH_FORCE_ALIGN_CHECK`, `XXH_NO_INLINE_HINTS`, `XXH3_INLINE_SECRET`, `XXH32_ENDJMP`, `XXH_DEBUGLEVEL`.
- **Version**
  - `XXH_VERSION_MAJOR/MINOR/RELEASE = 0.8.2`.
- **XXH3 constants**
  - `XXH3_SECRET_SIZE_MIN=136`, `XXH3_SECRET_DEFAULT_SIZE=192`, `XXH3_INTERNALBUFFER_SIZE=256`, `XXH3_MIDSIZE_MAX=240`.
- **Vector backend selection**
  - `XXH_VECTOR` auto-detects among scalar/SSE2/AVX2/AVX512/NEON/VSX/SVE and binds function pointers/macros accordingly.

### Dependencies
- Standard headers: `stddef.h`, `stdint.h`/fallbacks, `string.h`, `limits.h`, `stdlib.h`.
- Compiler intrinsics/ISA headers conditionally: `arm_neon.h`, `arm_sve.h`, `immintrin.h`, `emmintrin.h`, `intrin.h`, `altivec.h`, `s390intrin.h`.
- Heavily depends on compiler feature macros (`__has_builtin`, endian macros, ISA macros).

### Integration role
- Core reusable hashing utility under `zstd/lib/common`.
- Namespacing (`ZSTD_...`) enables embedding without global symbol conflicts.
- Supports both:
  - **library mode** (declarations only, link external object), and
  - **header-implementation mode** (inline/private API for per-TU optimization).

### Risks / gotchas
- **XXH3 alignment requirements**: `XXH3_state_s` requires 64-byte alignment; must use `XXH3_createState()`/`XXH3_freeState()` or proper stack alignment.
- **Secret lifetime contract**: `_reset_withSecret()` stores pointer; secret must outlive streaming session.
- **Unstable ABI section**: `XXH_STATIC_LINKING_ONLY` structs are not stable across versions.
- **Non-cryptographic hash**: unsuitable for cryptographic integrity/security use.
- **Config-sensitive UB/perf**: aggressive modes (`XXH_FORCE_MEMORY_ACCESS=2`) may be non-portable on strict-alignment targets.
- **Chunk boundary note**: this chunk ends mid-file (near AVX2 optimization-pragma tail), so closing macros and any trailing logic are in chunk 2.

### Study notes
- Read in this order for comprehension:
  1. Public API groups (`XXH32`, `XXH64`, `XXH3`, streaming/canonical).
  2. Macro gates controlling compile surface (`XXH_NO_XXH3`, `XXH_NO_STREAM`, inline/private/static-only).
  3. Scalar reference paths (`XXH32_*`, `XXH64_*`, `XXH3_*_scalar`).
  4. Vector specializations and backend dispatch macros.
- Key mental model: same hash families exposed via one-shot + streaming + canonical conversion, with backend selected by compile-time platform macros.

### Chunk 2: `chunk-94c9909d5fd8-00002-of-00002`

## CHUNK: `sources/base-system/zstd/lib/common/xxhash.h` (bytes 262144–262488)

### Purpose
This fragment is the header epilogue that closes conditional compilation and C/C++ linkage scopes for `xxhash.h`. It finalizes compile-option handling and ends feature guards.

### Important symbols / configuration
- `__GNUC__`, `!__clang__`, `__OPTIMIZE__`, `XXH_SIZE_OPT <= 0`:
  - Used to gate `#pragma GCC pop_options` so GCC-only option state is restored under matching optimization conditions.
- `__cplusplus`:
  - Closes `extern "C"` block for C++ consumers.
- `XXH_NO_LONG_LONG`, `XXH_NO_XXH3`, `XXH_IMPLEMENTATION`:
  - Closing `#endif` guards indicate major feature/implementation toggles were active earlier in the file.

### Dependencies
- Compiler preprocessor behavior (GCC vs Clang detection).
- GCC pragma stack semantics (`push_options`/`pop_options` pairing expected from earlier code).
- C/C++ linkage conventions (`extern "C"`).

### Integration role
- Acts as structural closure for the whole header’s macro/feature layout.
- Ensures translation units including this file exit with balanced preprocessor scopes and restored compiler options.

### Risks
- If earlier `#pragma GCC push_options` conditions diverge from this `pop_options` guard, pragma stack imbalance could occur.
- Misconfigured feature macros (`XXH_NO_XXH3`, `XXH_NO_LONG_LONG`, etc.) can exclude code paths unexpectedly.
- Partial edits near closing guards are high-risk for mismatched `#if/#endif` nesting.

### Study notes
- Verify matching `push_options` block earlier in the same header under identical conditions.
- Trace where `XXH_SIZE_OPT` is defined to understand optimization-path behavior.
- Because this is only the file tail, functional hashing logic is not visible in this chunk.
