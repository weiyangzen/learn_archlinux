## `sources/graphics/vulkan-validation-layers/layers/external/xxhash.h` (chunk `chunk-147fa5e7b023-00001-of-00002`)

**Purpose**
- Single-header vendor copy of xxHash (v0.8.3) exposing public API and, when enabled by macros, full implementation.
- Provides fast non-cryptographic hashing families: `XXH32`, `XXH64`, and `XXH3` (64/128-bit), including one-shot, streaming, canonical-endian conversions, and advanced secret/seed APIs.

**Important symbols / configuration**
- Build mode and visibility:
- `XXH_INLINE_ALL`, `XXH_PRIVATE_API`, `XXH_IMPLEMENTATION`, `XXH_STATIC_LINKING_ONLY`, `XXH_NAMESPACE`, `XXH_PUBLIC_API`.
- Feature toggles:
- `XXH_NO_STREAM`, `XXH_NO_XXH3`, `XXH_NO_LONG_LONG`, `XXH_NO_STDLIB`.
- Tuning/perf macros:
- `XXH_FORCE_MEMORY_ACCESS`, `XXH_FORCE_ALIGN_CHECK`, `XXH_SIZE_OPT`, `XXH_NO_INLINE_HINTS`, `XXH3_INLINE_SECRET`, `XXH32_ENDJMP`, `XXH_VECTOR`, `XXH_ACC_ALIGN`, `XXH_PREFETCH_DIST`.
- Core API groups:
- `XXH32*`, `XXH64*`, `XXH3_64bits*`, `XXH3_128bits*`, `XXH128*`, plus canonical conversion structs/types.
- Streaming state structs exposed only in static-linking/implementation mode; `XXH3_state_s` has strict 64-byte alignment requirement.

**Dependencies**
- Standard headers: `stddef.h`, `stdint.h`/`inttypes.h` fallbacks, `limits.h`, `string.h`, `stdlib.h` (unless disabled), optional `assert.h`.
- SIMD/compiler intrinsics by target: SSE2/AVX2/AVX512, NEON/SVE, VSX, LSX/LASX, RVV, MSVC intrinsics.
- Heavy compile-time branching for compiler/ISA portability and optimization.

**Integration role in this repo**
- External third-party utility likely used by Vulkan validation layers for fast hashing/data fingerprinting.
- Header can act as declaration-only or implementation unit depending on integration macros; namespace/prefix controls help avoid symbol clashes in large dependency graphs.

**Risks / gotchas**
- ABI instability if consumers rely on `XXH_STATIC_LINKING_ONLY` internals across versions/dynamic linking.
- Alignment-sensitive paths (`XXH3_state_t`, SIMD accumulators) can break if allocation contract is bypassed.
- Secret-based streaming resets require secret lifetime to outlive hash session.
- Non-cryptographic hash: comments explicitly note collision/security caveats (including known seed-dependent multicollision behavior in certain XXH3 64-bit ranges).
- Behavior/performance can change significantly with macro choices and compiler autovectorization.
- Historical bug note present for `XXH3_128bits_reset_withSecretandSeed` in versions `<=0.8.2` (important for comparing old persisted hashes).

**Study notes**
- This chunk includes full XXH32/XXH64 public + implementation paths and major XXH3 internals (short/mid/long input strategies, vector backends, streaming core).
- Public precondition contract is consistent: input may be `NULL` only when length is `0`.
- Key architecture pattern: length-based dispatch (`0-16`, `17-128`, `129-240`, long path) + secret/seed variants sharing common internals.
- Chunk ends mid-implementation (`XXH3_len_17to128_128b`), so final XXH3 128-bit completion and any trailing declarations are in the next chunk.
