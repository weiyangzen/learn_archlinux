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
