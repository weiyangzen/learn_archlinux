# Research: sources/gaming/wine/libs/tomcrypt/src/hashes/sha3.c

Source group: `group-020206-6604c18a17fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/libs/tomcrypt/src/hashes/md2.c`
- **Purpose**: Implements MD2 (RFC 1319-style, 128-bit digest, 16-byte block) and registers it via `md2_desc`.
- **Important symbols/config**:
  - `md2_desc` (`name/id/digest/block/OID/init/process/done/test`).
  - `PI_SUBST[256]` substitution table used in both checksum and compression.
  - `md2_update_chksum()`, `md2_compress()`, `md2_init/process/done/test`.
  - Gated by `#ifdef LTC_MD2`; optional cleanup under `LTC_CLEAN_STACK`; self-tests under `LTC_TEST`.
- **Dependencies**:
  - `tomcrypt.h` types/macros (`hash_state`, `LTC_ARGCHK`, `XMEMCPY`, `zeromem`, `MIN`, error codes).
  - `compare_testvector()` for known-answer tests.
- **Integration role**: Legacy hash provider plugged into LibTomCrypt descriptor dispatch; likely reachable through Wine crypto consumers that enumerate registered hashes.
- **Risks**:
  - **Cryptographically obsolete** (collision resistance broken class of legacy hashes).
  - Subtle RFC/reference behavior mismatch is explicitly noted in checksum logic; future refactors risk compatibility if “corrected”.
  - Manual buffer/curlen handling; relies on strict state invariants.
- **Study notes**:
  - MD2 is structurally different from MD4/MD5/SHA-family (checksum + 48-byte internal `X` transform, not Merkle-Damgård word schedule style).
  - `md2_done()` hashes padding block, then checksum block.

---

### `sources/gaming/wine/libs/tomcrypt/src/hashes/md4.c`
- **Purpose**: MD4 implementation (128-bit digest, 64-byte block), descriptor `md4_desc`.
- **Important symbols/config**:
  - Round macros: `F/G/H`, `FF/GG/HH`, rotation constants `S11..S34`.
  - Core compressor `md4_compress` (`_md4_compress` with `LTC_CLEAN_STACK` wrapper).
  - `HASH_PROCESS(md4_process, md4_compress, md4, 64)` macro-generated streaming update path.
  - `LTC_MD4`, `LTC_CLEAN_STACK`, `LTC_TEST`.
- **Dependencies**:
  - Endian helpers `LOAD32L`, `STORE32L`, `STORE64L`; rotation `ROLc`.
  - Shared hash framework in `tomcrypt.h`.
- **Integration role**: Another pluggable legacy hash descriptor for API compatibility.
- **Risks**:
  - **MD4 is insecure** (practical collisions).
  - Macro-heavy rounds are hard to audit; small edit errors can silently corrupt output.
  - Length/padding correctness depends on shared `HASH_PROCESS` contract.
- **Study notes**:
  - Standard MD4 IV used in `md4_init`.
  - Finalization writes bit length little-endian (`STORE64L`), consistent with MD4 spec.

---

### `sources/gaming/wine/libs/tomcrypt/src/hashes/md5.c`
- **Purpose**: MD5 implementation (128-bit digest), descriptor `md5_desc`.
- **Important symbols/config**:
  - Boolean funcs `F/G/H/I`; step macros `FF/GG/HH/II`.
  - Two compressor styles:
    - `LTC_SMALL_CODE`: looped tables (`Worder`, `Rorder`, `Korder`).
    - default: fully unrolled rounds for speed.
  - `HASH_PROCESS(md5_process, md5_compress, md5, 64)`.
- **Dependencies**:
  - `tomcrypt.h` primitives (`LOAD32L`, `STORE32L`, `STORE64L`, `ROLc/ROL`, error macros).
  - Optional stack scrubbing via `burn_stack` and `zeromem`.
- **Integration role**: Widely-used compatibility hash in legacy protocols/filesystems inside Wine ecosystem.
- **Risks**:
  - **MD5 is collision-broken**; unsafe for signatures/integrity against active attackers.
  - Dual code paths (`LTC_SMALL_CODE` vs unrolled) increase maintenance/test surface.
- **Study notes**:
  - Same IV pattern as MD4/SHA1 family start words.
  - Self-test table includes sentinel `{ NULL, {0} }` loop termination (slightly different style vs other files).

---

### `sources/gaming/wine/libs/tomcrypt/src/hashes/rmd128.c`
- **Purpose**: RIPEMD-128 implementation, descriptor `rmd128_desc`.
- **Important symbols/config**:
  - Dual-lane round macros: main lane `FF/GG/HH/II`, parallel lane `FFF/GGG/HHH/III`.
  - `rmd128_compress` performs 4 rounds per lane then cross-lane combine.
  - OID present (`1.0.10118.3.0.50`).
- **Dependencies**:
  - `LOAD32L/STORE32L/STORE64L`, `ROLc`, `HASH_PROCESS`.
  - Shared test harness and error/arg-check macros.
- **Integration role**: Optional RIPEMD family member for algorithm coverage/interoperability.
- **Risks**:
  - 128-bit digest is legacy-strength; not ideal for new security design.
  - Parallel-lane mixing logic is easy to break with minor ordering mistakes.
- **Study notes**:
  - `rmd128_init` IV mirrors MD4-like constants.
  - Final combine updates state in nontrivial order; key area for regression tests.

---

### `sources/gaming/wine/libs/tomcrypt/src/hashes/rmd160.c`
- **Purpose**: RIPEMD-160 implementation (20-byte digest), descriptor `rmd160_desc`.
- **Important symbols/config**:
  - Five funcs `F..J`, ten step macros (`FF..JJ`, `FFF..JJJ`) for dual-lane 5-round structure.
  - `rmd160_compress` with lane-specific constants and final cross-combine.
  - `HASH_PROCESS(..., 64)` and standard Merkle-Damgård finalize.
- **Dependencies**:
  - Same LibTomCrypt core macros/helpers as other 32-bit word hashes.
- **Integration role**: Stronger RIPEMD variant; often used for compatibility (e.g., historic wallet/tooling ecosystems).
- **Risks**:
  - Older design vs SHA-2/SHA-3; still legacy-adjacent for new systems.
  - Highly macro/unrolled logic is correctness-sensitive.
- **Study notes**:
  - Big distinction from SHA1: dual parallel lanes with different constants/orderings.
  - Self-tests include multi-block canonical vector (`abcdbc...`).

---

### `sources/gaming/wine/libs/tomcrypt/src/hashes/rmd256.c`
- **Purpose**: RIPEMD-256 implementation (32-byte digest), descriptor `rmd256_desc`.
- **Important symbols/config**:
  - 8-word state (`state[0..7]`), dual-lane 4-round design with intermediate lane swaps (`tmp = aa/ bb/ cc/ dd` exchanges).
  - Macros `FF..II` and parallel `FFF..III`.
  - OID set to `1.3.36.3.2.3`.
- **Dependencies**:
  - Common `tomcrypt.h` hashing framework/macros and `HASH_PROCESS`.
- **Integration role**: Extended-output RIPEMD option for compatibility/algorithm completeness.
- **Risks**:
  - Rarely used algorithm; lower ecosystem scrutiny than SHA-2/3.
  - Swap points between lanes are subtle and easy to regress.
- **Study notes**:
  - Output comment in `rmd256_done` says “16 bytes” but implementation outputs 32 bytes (`8 * 4`); comment-level inconsistency to keep in mind.
  - Initialization uses asymmetric second-lane IV constants (not just duplicated first lane).

---

### `sources/gaming/wine/libs/tomcrypt/src/hashes/rmd320.c`
- **Purpose**: RIPEMD-320 implementation (40-byte digest), descriptor `rmd320_desc`.
- **Important symbols/config**:
  - 10-word state with dual-lane 5-round processing and periodic lane swaps (`aa..ee` with `aaa..eee`).
  - Descriptor has **no OID** (`{0}, 0`) and comment notes none exists.
  - `HASH_PROCESS(..., 64)` and standard finalize/pad flow.
- **Dependencies**:
  - Shared LibTomCrypt macros/helpers; test vectors via `compare_testvector`.
- **Integration role**: High-output RIPEMD variant for niche compatibility.
- **Risks**:
  - Comment in `rmd320_done` says destination is 20 bytes, but code outputs 40 bytes (`10 * 4`): documentation mismatch risk.
  - Niche algorithm may get less runtime coverage in downstream Wine usage.
- **Study notes**:
  - Structurally similar to RIPEMD-160 but doubled state/lane result width.
  - No ASN.1 OID means some DER/X.509 contexts may not represent it cleanly.

---

### `sources/gaming/wine/libs/tomcrypt/src/hashes/sha1.c`
- **Purpose**: SHA-1 implementation (20-byte digest), descriptor `sha1_desc`.
- **Important symbols/config**:
  - Round funcs `F0..F3`; schedule expansion to `W[80]`.
  - `LTC_SMALL_CODE` loop-rotate variant vs partially unrolled fast path.
  - Big-endian load/store (`LOAD32H`, `STORE32H`, `STORE64H`) unlike MD4/MD5/RIPEMD files.
- **Dependencies**:
  - Core macros/types in `tomcrypt.h`; `HASH_PROCESS` for streaming.
- **Integration role**: Legacy standard hash needed for old protocol/file compatibility.
- **Risks**:
  - **SHA-1 is collision-broken** for adversarial use.
  - Endianness differences from MD/RIPEMD family are a common porting pitfall.
- **Study notes**:
  - Compressor defines local `FF0..FF3` macros then `#undef`s them, reducing global macro pollution.
  - Good file to compare with SHA-2 code for shared finalize pattern and different compression math.

---

### `sources/gaming/wine/libs/tomcrypt/src/hashes/sha3.c`
- **Purpose**: SHA-3 and SHAKE sponge implementation (SHA3-224/256/384/512 descriptors + XOF support).
- **Important symbols/config**:
  - Descriptors: `sha3_224_desc`, `sha3_256_desc`, `sha3_384_desc`, `sha3_512_desc` with proper SHA-3 OIDs.
  - Core constants/tables: `SHA3_KECCAK_SPONGE_WORDS=25`, `SHA3_KECCAK_ROUNDS=24`, `keccakf_rndc/rotc/piln`.
  - `keccakf()` implements Theta/Rho+Pi/Chi/Iota.
  - Init sets `capacity_words`; `sha3_shake_init(num)` supports only 128/256.
  - Domain-separation suffixes:
    - SHA-3 finalize uses `0x06`.
    - SHAKE finalize uses `0x1F`.
- **Dependencies**:
  - 64-bit helpers (`LOAD64L`, `STORE64L`, `ROL64`, `CONST64`) and memory macros (`XMEMSET`, `XMEMCPY`).
  - Uses shared `hash_state` fields specialized for sponge (`saved`, `byte_index`, `word_index`, `xof_flag`, `sb`).
- **Integration role**: Modern hash/XOF backend in LibTomCrypt, likely preferred for new secure hashing needs.
- **Risks**:
  - Stateful XOF API: calling pattern mistakes (`sha3_shake_done` re-entry semantics) can produce incorrect streams.
  - Capacity/rate math is compact but non-obvious; easy to break in refactors.
- **Study notes**:
  - `sha3_done()` copies `capacity_words * 4` bytes, which maps to digest length because `capacity = 2*digest`.
  - `sha3_shake_done()` is intentionally multi-call and tracks `xof_flag`/`byte_index` for continued squeezing.

