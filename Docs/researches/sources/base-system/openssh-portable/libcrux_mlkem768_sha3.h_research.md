# Research: sources/base-system/openssh-portable/libcrux_mlkem768_sha3.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/openssh-portable/libcrux_mlkem768_sha3.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/openssh-portable/libcrux_mlkem768_sha3.h/chunk-888a9ba1b8cd-00001-of-00002_research.md` |
| 2 | 262144-427711 | `Docs/researches/chunks/sources/base-system/openssh-portable/libcrux_mlkem768_sha3.h/chunk-888a9ba1b8cd-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-888a9ba1b8cd-00001-of-00002`

### `sources/base-system/openssh-portable/libcrux_mlkem768_sha3.h` (chunk `00001/00002`)

**Purpose**
- Amalgamated, generated C header embedding portable ML-KEM-768 + SHA3/SHAKE primitives (from libcrux toolchain: Charon/Eurydice/Karamel/F*).
- Provides low-level utilities, constant-time helpers, hash/XOF implementations, Kyber/ML-KEM vector arithmetic, NTT, serialization, and key/ciphertext type plumbing used by higher-level KEM operations.

**Important symbols / configuration**
- Runtime/portability glue:
- `KRML_MUSTINLINE`, `KRML_NOINLINE`, `KRML_HOST_EXIT(x) -> fatal_f("internal error")`.
- `Eurydice_slice` + many `Eurydice_*` slice/array macros are core data movement abstraction.
- Endianness and numeric helpers: `store64_le`, `load64_le`, `core_num__u64__rotate_left`, etc.
- ML-KEM constants:
- `LIBCRUX_ML_KEM_CONSTANTS_*` (shared secret 32, ring coeffs 256, 12-bit coeff encoding).
- ML-KEM-768 specifics: rank `3`, ciphertext `1088`, public key `1184`, private key material `2400`, secret key aggregate sizing macros.
- Constant-time API:
- `libcrux_ml_kem_constant_time_ops_compare*`, `*_select_*`, compare-then-select shared secret path.
- SHA3/SHAKE portable core:
- Keccak-f[1600] steps (`theta`, `rho`, `pi`, `chi`, `iota`), round constants table, rates for SHA3-224/256/384/512 and SHAKE128/256.
- Incremental XOF state types:
- `libcrux_sha3_generic_keccak_xof_KeccakXofState_e2` (rate 136, SHAKE256),
- `..._97` (rate 168, SHAKE128).
- Vector/poly arithmetic:
- `PortableVector` (16×`int16_t`) operations: add/sub, Barrett/Montgomery reduction, compression/decompression (1/4/10/12-bit lanes), serialization/deserialization, rejection sampling.
- NTT/invNTT and binomial multiply routines using `ZETAS_TIMES_MONTGOMERY_R`.

**Dependencies**
- C runtime: `memcpy`, `memcmp`, `memset`, `malloc`, `fprintf`, `exit`-style behavior.
- OpenSSH integration via `fatal_f` on unrecoverable internal errors.
- Assumes caller-provided valid slice lengths and buffer sizing; many routines are thin wrappers over slice macros.

**Integration role**
- This file is the portable crypto backend likely consumed by OpenSSH post-quantum KEX paths.
- It bridges generated formal-crypto code into OpenSSH’s C environment without external libcrux linkage.
- Hashing and KEM math are colocated to keep a self-contained build artifact.

**Risks / review points**
- Fail-fast behavior: multiple `unwrap_*` and match-default paths abort via `KRML_HOST_EXIT`; malformed inputs can terminate process.
- Safety relies on preconditions: slice macros and conversions do not add robust runtime bounds validation.
- Side-channel caveat explicitly noted for at least one path (`cond_subtract_3329` marked not secret-independent).
- Large generated surface increases audit difficulty; function names are auto-generated/suffixed and easy to misuse.
- Secret lifecycle: visible copying of key material; no obvious zeroization in this chunk.

**Study notes**
- Read this as layered modules:
- `eurydice_glue` (infrastructure) -> `mlkem_core` (types/constants) -> `ct_ops` -> `sha3_portable` -> `mlkem768_portable`.
- `_b8`, `_ea`, `_c6`, etc. suffixes are monomorphization artifacts, not semantic variants.
- This chunk ends mid-module (`libcrux_ml_kem.polynomial...`), so higher-level keygen/encap/decap flow is likely in chunk `00002/00002`.

### Chunk 2: `chunk-888a9ba1b8cd-00002-of-00002`

## `sources/base-system/openssh-portable/libcrux_mlkem768_sha3.h` (chunk `00002/00002`)

### Purpose
This chunk is the core **ML-KEM-768 portable implementation** (Kyber, SHA3 backend) for:
- IND-CPA: keygen/encrypt/decrypt
- IND-CCA: encapsulate/decapsulate, key validation
- Packed and unpacked APIs
- Serialization/compression, NTT/inverse NTT, sampling (uniform + CBD)

It is heavily monomorphized C generated from Rust-style generic code.

### Important symbols / configuration
- Parameterization is fixed to ML-KEM-768:
  - `K=3`, `CIPHERTEXT_SIZE=1088`, `PUBLIC_KEY_SIZE=1184`, `SECRET_KEY_SIZE=2400`
  - `U_COMPRESSION_FACTOR=10`, `V_COMPRESSION_FACTOR=4`
  - `ETA1=2`, `ETA2=2`
- Core flows:
  - Decrypt path: `libcrux_ml_kem_ind_cpa_decrypt_42` → `_decrypt_unpacked_42`
  - Encrypt path: `libcrux_ml_kem_ind_cpa_encrypt_2a` → `_encrypt_unpacked_2a`
  - KEM decap/encap: `libcrux_ml_kem_ind_cca_decapsulate_62`, `_encapsulate_ca`
  - Keygen: `libcrux_ml_kem_ind_cca_generate_keypair_15`, unpacked variants
- Arithmetic/transform primitives:
  - NTT / inverse NTT layers (`libcrux_ml_kem_ntt_*`, `libcrux_ml_kem_invert_ntt_*`)
  - Pointwise multiply/add/reduce (`*_ntt_multiply_*`, `*_add_*`, `*_barrett_reduce_*`)
- Sampling:
  - Uniform rejection sampling from SHAKE128 XOF stream (`sample_from_xof`, `sample_from_uniform_distribution_next_*`)
  - CBD sampling (`sample_from_binomial_distribution_2_ea`)
- API ergonomics at end:
  - Type aliases: `libcrux_mlkem768_pk/sk/ciphertext/keypair`
  - PRNG input lengths: `LIBCRUX_ML_KEM_KEY_PAIR_PRNG_LEN=64`, `LIBCRUX_ML_KEM_ENC_PRNG_LEN=32`

### Dependencies
- SHA3/Shake primitives: `libcrux_sha3_portable_*`
- Vector backend ops: `libcrux_ml_kem_vector_portable_*`
- Slice/array runtime helpers: `Eurydice_*`
- Constant-time selection/compare helpers: `libcrux_ml_kem_constant_time_ops_*`
- Type codecs/wrappers: `libcrux_ml_kem_types_*`, `libcrux_ml_kem_utils_*`

### Integration role
This header provides the full portable ML-KEM-768 engine used by OpenSSH’s vendored `libcrux` path, including:
- deterministic keygen from 64-byte randomness,
- encapsulation/decapsulation with implicit rejection,
- (de)serialization and key validation helpers for both packed and unpacked representations.

### Risks / concerns
- **Stack/memory pressure:** many large local arrays and copies (`1088`, `1184`, `2400` byte buffers; `[3][3]` polynomial matrices). Comment explicitly notes decapsulation may run OOM on some machines.
- **Performance overhead:** frequent `memcpy` due Rust-by-value lowering; monomorphized wrappers add call volume.
- **Loop behavior:** rejection-sampling loops run until enough coefficients are accepted (expected finite, but variable runtime).
- **Maintenance/readability:** generated symbol names and duplicated wrappers are difficult to audit manually.

### Study notes
- Map to FIPS 203 algorithms from inline comments:
  - Alg 12 (CPA keygen), 13 (CPA encrypt), 14 (CPA decrypt), 6/7 (sampling).
- For auditing, start from top-level APIs:
  - `*_portable_generate_key_pair`, `*_portable_encapsulate`, `*_portable_decapsulate`
  - then trace into CPA internals and NTT/sampling layers.
- Separate public-data parsing paths (`deserialize_*_reduced`) from secret-data arithmetic to reason about side-channel boundaries.
