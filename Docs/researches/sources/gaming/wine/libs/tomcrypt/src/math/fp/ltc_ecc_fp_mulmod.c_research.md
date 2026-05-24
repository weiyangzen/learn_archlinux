# Research: sources/gaming/wine/libs/tomcrypt/src/math/fp/ltc_ecc_fp_mulmod.c

Source group: `group-020214-c62b55e47740`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/libs/tomcrypt/src/math/fp/ltc_ecc_fp_mulmod.c`

**Purpose**
- Implements fixed-point acceleration for ECC scalar multiplication in LibTomCrypt when `LTC_MECC && LTC_MECC_FP` are enabled.
- Caches precomputed point tables (LUTs) for frequently reused base points to speed repeated `k*G` and (optionally) Shamir `kA*A + kB*B`.

**Key symbols and configuration**
- `FP_ENTRIES` (default `16`): cache slots.
- `FP_LUT` (default `8`, enforced `2..12`): window size; LUT size is `1 << FP_LUT`.
- `fp_cache[]`: per-entry `{g, LUT[], mu, lru_count, lock}`.
- `ltc_ecc_fp_lock`: global mutex protecting cache and operations in this module.
- `lut_orders[]`: large static table giving Hamming weight and decomposition terms used to build LUT entries in increasing weight order.

**Core flow**
- `_find_base`: locate cached base point by exact `(x,y,z)` comparison.
- `_find_hole`: LRU-like victim selection among unlocked entries; frees old slot.
- `_add_entry`: allocates point + LUT skeleton.
- `_build_lut`: builds Montgomery-domain fixed-point table; later converts LUT entries to affine-like `(x,y)` with `z=NULL`.
- `_accel_fp_mul`: fast scalar multiply using spread-bit extraction and LUT adds.
- `_accel_fp_mul2add` (`LTC_ECC_SHAMIR`): dual-scalar variant using two cached LUTs.
- Public API:
  - `ltc_ecc_fp_mulmod`
  - `ltc_ecc_fp_mul2add` (if Shamir enabled)
  - cache management: `ltc_ecc_fp_free`, `ltc_ecc_fp_add_point`, `ltc_ecc_fp_tablelock`
  - state I/O: `ltc_ecc_fp_save_state`, `ltc_ecc_fp_restore_state`

**Dependencies**
- Big-int and ECC backend via `tomcrypt.h`: `mp_*` (`mp_mulmod`, `mp_invmod`, `mp_montgomery_*`, etc.), `ltc_mp.ecc_ptadd/ecc_ptdbl`.
- Curve metadata: `ltc_ecc_sets[]` (used for scalar reduction by curve order).
- ASN.1 DER helpers for cache serialization (`der_encode_sequence`, `der_decode_sequence_multi`, etc.).

**Integration role**
- Acts as an optimization layer over generic ECC ops:
  - falls back to `ltc_ecc_mulmod` / `ltc_ecc_mul2add` when cache/LUT is unavailable.
  - automatically promotes entries to accelerated mode once `lru_count == 2` (second use), or immediately via `ltc_ecc_fp_add_point`.

**Risks / caveats**
- Side-channel risk: scalar-dependent branches and LUT indexing in `_accel_fp_mul*` are not constant-time.
- Global mutex held across expensive setup/build/compute can create contention in multithreaded use.
- Hardcoded scalar buffer `kb[128]` limits accepted scalar byte size (checked, but still a fixed upper bound).
- Error-path detail loss: `_build_lut` sets `err = CRYPT_MEM` at `ERR`, which can mask non-memory failures.
- Cache matching requires identical projective `(x,y,z)` representation; mathematically same affine point with different `z` won’t match.

**Study notes**
- The LUT construction strategy is unusual: bits are “spaced” by `bitlen/FP_LUT`, then combined by Hamming-weight schedule (`lut_orders`), reducing repeated additions during precompute.
- Saved cache format stores only LUT `(x,y)` plus `mu`; `z` is intentionally omitted for LUT entries and rebuilt usage assumes that format.
- `lock` field supports pinning entries (manual prewarm + eviction control), useful for long-lived known bases.

