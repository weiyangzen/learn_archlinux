### Chunk Notes: `sources/graphics/mesa/src/util/xxhash.h` (`chunk-76b0b59fa287-00002-of-00002`)

**Purpose (in this chunk)**
- Implements the tail of XXH3 128-bit streaming/public utilities.
- Provides:
  - 128-bit state API wrappers (`reset/update/digest`) built on 64-bit state internals.
  - 128-bit comparison/canonicalization helpers.
  - Secret-generation helpers for XXH3 custom secrets.

**Important symbols and behavior**
- `XXH3_128bits_reset_withSeed`, `XXH3_128bits_reset_withSecretandSeed`, `XXH3_128bits_update`:
  - Thin delegations to corresponding `XXH3_64bits_*` state functions.
- `XXH3_128bits_digest`:
  - Chooses secret source: `extSecret` or `customSecret`.
  - Long-input path (`totalLen > XXH3_MIDSIZE_MAX`): builds accumulators via `XXH3_digest_long`, finalizes with `XXH3_finalizeLong_128b`.
  - Short-input path: uses `XXH3_128bits_withSeed` or `XXH3_128bits_withSecret` depending on `useSeed`.
- `XXH128_isEqual`, `XXH128_cmp`:
  - Equality via `memcmp` over compact struct.
  - Ordering compares `high64` first, then `low64` (qsort-compatible comparator).
- Canonical conversion:
  - `XXH128_canonicalFromHash` writes big-endian canonical form, swapping on little-endian CPUs.
  - `XXH128_hashFromCanonical` reads BE64 halves back.
- Secret generation:
  - `XXH3_generateSecret`: validates buffer/min size, repeats `customSeed` to fill buffer, then scrambles 16-byte segments with chained `XXH128` hashes and XOR combine (`XXH3_combine16`).
  - `XXH3_generateSecret_fromSeed`: derives default-size secret from 64-bit seed via `XXH3_initCustomSecret`.

**Dependencies and configuration knobs**
- C stdlib: `string.h` (`memcmp`, `memcpy`).
- Internal XXH primitives/macros: `XXH_memcpy`, `XXH_readBE64`, `XXH_writeLE64`, `XXH_swap64`, `XXH128`, constants like `XXH3_SECRET_SIZE_MIN`, `XXH_SECRET_DEFAULT_SIZE`.
- Compile-time controls:
  - `XXH_NO_STREAM`, `XXH_NO_LONG_LONG`, `XXH_NO_XXH3`, `XXH_IMPLEMENTATION`.
  - Debug/runtime guard style via `XXH_DEBUGLEVEL`.
  - Compiler optimization pragma pop for AVX2/GCC block.

**Integration role**
- Serves as final public API layer for XXH3 128-bit operations and canonical formatting.
- Bridges stateful hashing internals to externally consumable, portable hash values and customizable secret material.

**Risks / caveats**
- `XXH128_isEqual` uses `memcmp` (not constant-time); fine for hashing semantics, unsuitable for side-channel-sensitive secret comparisons.
- Correctness of long digest path depends on invariants like `secretLimit + XXH_STRIPE_LEN` (asserted).
- Release-mode safety depends on explicit error checks; some assumptions are assertion-only in debug paths.
- Secret generation is deterministic and hash-based; not cryptographic key derivation.

**Study notes**
- To fully understand behavior, follow definitions of `XXH3_64bits_*`, `XXH3_digest_long`, and `XXH3_finalizeLong_128b` (not in this chunk).
- Endianness handling in canonical APIs is central for cross-platform serialization compatibility.

