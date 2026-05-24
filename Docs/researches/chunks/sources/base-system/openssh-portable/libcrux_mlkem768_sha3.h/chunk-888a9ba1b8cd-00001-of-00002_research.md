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
