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
