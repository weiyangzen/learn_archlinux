# Research: sources/graphics/vulkan-validation-layers/layers/external/xxhash.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/vulkan-validation-layers/layers/external/xxhash.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/external/xxhash.h/chunk-147fa5e7b023-00001-of-00002_research.md` |
| 2 | 262144-278450 | `Docs/researches/chunks/sources/graphics/vulkan-validation-layers/layers/external/xxhash.h/chunk-147fa5e7b023-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-147fa5e7b023-00001-of-00002`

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

### Chunk 2: `chunk-147fa5e7b023-00002-of-00002`

## `sources/graphics/vulkan-validation-layers/layers/external/xxhash.h` (chunk `147fa5e7b023-00002-of-00002`)

### Purpose
This chunk contains the latter half of XXH3 128-bit implementation: mid/long-length hashing paths, public 128-bit APIs, streaming digest/reset/update wrappers, hash utility helpers (compare/canonical conversion), and secret-generation utilities used by XXH3.

### Important symbols and configuration
- `XXH3_len_129to240_128b(...)`: specialized path for `129..XXH3_MIDSIZE_MAX` inputs, with fixed 32-byte mixing schedule and stability-preserving loop behavior.
- `XXH3_hashLong_128b_internal(...)` + wrappers:
  - `XXH3_hashLong_128b_default`
  - `XXH3_hashLong_128b_withSecret`
  - `XXH3_hashLong_128b_withSeed`
  - `XXH3_hashLong_128b_withSeed_internal`
- `XXH3_128bits_internal(...)`: central dispatcher by length (`<=16`, `<=128`, `<=MIDSIZE`, long path).
- Public APIs:
  - `XXH3_128bits`, `XXH3_128bits_withSecret`, `XXH3_128bits_withSeed`, `XXH3_128bits_withSecretandSeed`, `XXH128`.
- Streaming APIs (`#ifndef XXH_NO_STREAM`):
  - reset/update/digest variants for 128-bit state.
- Utilities:
  - `XXH128_isEqual`, `XXH128_cmp`
  - `XXH128_canonicalFromHash`, `XXH128_hashFromCanonical`
- Secret generation:
  - `XXH3_generateSecret`, `XXH3_generateSecret_fromSeed`, helper `XXH3_combine16`.
- Build/config gates visible here:
  - `XXH_NO_STREAM`, `XXH_DEBUGLEVEL`, vector/GCC pragma guards, endian handling via `XXH_CPU_LITTLE_ENDIAN`.

### Dependencies
- Internal mixing/finalization primitives from earlier file regions: `XXH128_mix32B`, `XXH3_avalanche`, `XXH3_mergeAccs`, `XXH3_hashLong_internal_loop`, `XXH3_finalizeLong_64b`, `XXH3_accumulate`, `XXH3_scrambleAcc`, `XXH3_initCustomSecret`.
- Constants/macros/types: `XXH3_kSecret`, `XXH3_SECRET_SIZE_MIN`, `XXH_SECRET_DEFAULT_SIZE`, `XXH3_MIDSIZE_MAX`, primes, align macros, `XXH3_state_t`, `XXH128_hash_t`.
- Platform helpers: `XXH_memcpy`, `XXH_memcmp`, `XXH_readBE64/LE64`, `XXH_writeLE64`, `XXH_swap64`, asserts/static asserts.

### Integration role
- Provides the exported XXH3 128-bit surface used by callers needing deterministic fast non-cryptographic 128-bit hashing.
- Reuses the 64-bit streaming state/update pipeline and changes only finalization/output width.
- Secret-generation APIs support custom-seeded domains and long-hash secret material customization.

### Risks and edge considerations
- Contract-heavy preconditions (`secretSize >= XXH3_SECRET_SIZE_MIN`) are sometimes assert-only; production checks are selective.
- Performance-sensitive inlining/NO_INLINE behavior affects correctness indirectly via compiler optimization assumptions; comments note GCC `-Og` edge.
- `XXH3_128bits_withSecretandSeed` intentionally ignores caller secret for short inputs (`<= XXH3_MIDSIZE_MAX`) and uses default secret path; this is subtle API behavior.
- Canonical conversion depends on endian-correct transforms; misuse can break cross-platform byte-level comparisons.
- Not cryptographic; secret-generation here improves distribution/domain separation, not adversarial security.

### Study notes
- The architecture is length-tiered: short/mid specialized mixers, then stripe-based long accumulator + finalize.
- Streaming 128-bit is mostly adapter code over 64-bit streaming internals.
- Secret generation is two-stage: repeat seed bytes into buffer, then segment-wise XOR scrambling via chained `XXH128` outputs.
- Comments are performance-significant documentation; they explain loop bounds and branch placement choices that preserve hash stability and codegen quality.
