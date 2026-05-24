## `sources/graphics/mesa/src/util/xxhash.h` (chunk `00001/00002`)

### Purpose
- Bundles **xxHash v0.8.3** public API and implementation in one header (single-shot + streaming hashing).
- Provides three hash families:
  - `XXH32` (32-bit)
  - `XXH64` (64-bit)
  - `XXH3` (`64-bit` and `128-bit`, SIMD-optimized)
- Supports both library-style linking and header-inline embedding (`XXH_INLINE_ALL`/`XXH_PRIVATE_API`).

### Important symbols and configuration
- Build/link mode controls:
  - `XXH_INLINE_ALL`, `XXH_PRIVATE_API`, `XXH_IMPLEMENTATION`
  - `XXH_STATIC_LINKING_ONLY` (exposes unstable internals)
  - `XXH_NAMESPACE` (symbol prefixing to avoid collisions)
- Feature toggles:
  - `XXH_NO_STREAM`, `XXH_NO_LONG_LONG`, `XXH_NO_XXH3`, `XXH_NO_STDLIB`
- Performance/portability tuning:
  - `XXH_FORCE_MEMORY_ACCESS` (unaligned read strategy)
  - `XXH_SIZE_OPT`, `XXH_FORCE_ALIGN_CHECK`, `XXH_NO_INLINE_HINTS`
  - `XXH_VECTOR` (`SCALAR/SSE2/AVX2/AVX512/NEON/VSX/SVE/LSX`)
  - `XXH_ACC_ALIGN`, `XXH3_NEON_LANES`, prefetch knobs
- Core API types:
  - `XXH32_hash_t`, `XXH64_hash_t`, `XXH128_hash_t`
  - stream states: `XXH32_state_t`, `XXH64_state_t`, `XXH3_state_t`
  - canonical big-endian forms: `XXH32_canonical_t`, `XXH64_canonical_t`, `XXH128_canonical_t`
- XXH3 constants:
  - `XXH3_SECRET_SIZE_MIN` (136)
  - `XXH3_SECRET_DEFAULT_SIZE` (192)
  - `XXH3_INTERNALBUFFER_SIZE` (256)
  - `XXH3_MIDSIZE_MAX` (240)

### Dependencies
- Standard headers: `stddef.h`, `stdint.h/inttypes.h`, `string.h`, `stdlib.h`, `limits.h`, optional `assert.h`.
- Platform/compiler intrinsics conditionally included:
  - x86: `<emmintrin.h>`, `<immintrin.h>`, `<intrin.h>`
  - ARM: `<arm_neon.h>`, `<arm_sve.h>`
  - VSX/s390x: `<altivec.h>`, `<s390intrin.h>`
  - LoongArch: `<lsxintrin.h>`
- Heavy compile-time branching for compiler builtins/attributes (`__builtin_*`, MSVC intrinsics, alignment attributes).

### Integration role (in-repo)
- Acts as a **vendored hashing primitive** under Mesa `src/util`.
- Can be consumed as:
  - external object/library API, or
  - header-inlined implementation for call-site optimization.
- Exposes stable public API and optional unstable internals for static-link-only use cases.

### Risks / caveats
- `XXH_STATIC_LINKING_ONLY` internals are explicitly **ABI-unstable**; unsafe with dynamic linking.
- `XXH3_state_t` requires strict alignment (64-byte); must use `XXH3_createState()`/`XXH3_freeState()` or correctly aligned stack storage.
- Contract assumptions are strict:
  - input pointer may be `NULL` only when `length == 0`.
  - secret-based APIs require `secretSize >= XXH3_SECRET_SIZE_MIN`.
- Some memory access modes (`XXH_FORCE_MEMORY_ACCESS=1/2`) rely on implementation-defined behavior; portability risk.
- Performance is highly compiler/ISA dependent; code contains multiple “UGLY HACK” fences/pragmas to counter autovectorization regressions.
- Chunk ends mid-function (`XXH3_128bits_reset_withSecret...`), so final 128-bit streaming tail and any remaining implementation details are not visible here.

### Study notes
- Useful reading order for this file:
  1. Public API blocks (`XXH32/64/3` one-shot + streaming + canonical conversion).
  2. Build-mode macros (`INLINE_ALL`, namespace remapping, static-linking section).
  3. Scalar implementations (`XXH32_*`, `XXH64_*`) to understand algorithm flow.
  4. XXH3 length-dispatch (`0-16`, `17-128`, `129-240`, long-key path).
  5. SIMD accumulate/scramble backends and `XXH_VECTOR` selection logic.
- For code audits, pay extra attention to:
  - state reset/update/digest invariants,
  - alignment-sensitive allocation paths,
  - secret lifecycle (`withSecret` streaming references external buffer).
