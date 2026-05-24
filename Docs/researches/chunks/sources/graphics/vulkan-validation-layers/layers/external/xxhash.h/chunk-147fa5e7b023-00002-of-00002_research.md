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
