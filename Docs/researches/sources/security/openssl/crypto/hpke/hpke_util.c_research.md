# Research: sources/security/openssl/crypto/hpke/hpke_util.c

Source group: `group-026877-1251c0676bb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/crypto/hpke/build.info`
- Purpose: OpenSSL build metadata wiring HPKE sources into `libcrypto`.
- Important configuration:
  - `LIBS=../../libcrypto` binds this component to `libcrypto`.
  - `$COMMON=hpke_util.c hpke.c` defines the HPKE source set.
  - `SOURCE[../../libcrypto]=$COMMON` registers both files for compilation into that library.
- Dependencies: Build-system variable expansion and OpenSSL crypto library target conventions.
- Integration role: Minimal glue layer; ensures HPKE implementation and utilities are shipped as part of core crypto.
- Risks:
  - If new HPKE source files are added and not included in `$COMMON`, features can compile out silently.
- Study notes:
  - This file is the entry point for discovering HPKE compilation scope in OpenSSL’s build graph.

## FILE: `sources/security/openssl/crypto/hpke/hpke.c`
- Purpose: Main RFC 9180 HPKE implementation and public API surface (`OSSL_HPKE_*`) for context lifecycle, key schedule, encapsulation/decapsulation, encrypt/decrypt, export, and helpers.
- Important symbols/configuration:
  - `struct ossl_hpke_ctx_st`: central mutable state (mode/role/suite, KEM/KDF/AEAD metadata, seq, derived secrets, PSK/auth/IKM inputs).
  - RFC label constants (`OSSL_HPKE_SEC51LABEL`, `..._KEY_LABEL`, `..._SECRET_LABEL`, etc.) used for labeled HKDF operations.
  - `OSSL_HPKE_MAXSIZE` temporary buffer cap for internal key-schedule buffers.
  - Core internal flow:
    - `hpke_encap` / `hpke_decap` derive shared secret via EVP KEM APIs.
    - `hpke_do_middle` performs HPKE key schedule and derives `nonce`, `key`, `exportersec`.
    - `hpke_aead_enc` / `hpke_aead_dec` perform AEAD with tag handling.
    - `hpke_seqnonce2buf` computes per-message nonce by XOR(base_nonce, seq).
  - Public APIs enforce sequencing and role/mode constraints (`OSSL_HPKE_CTX_new`, `OSSL_HPKE_encap`, `OSSL_HPKE_decap`, `OSSL_HPKE_seal`, `OSSL_HPKE_open`, `OSSL_HPKE_export`, etc.).
- Dependencies:
  - OpenSSL EVP stack (`EVP_PKEY_*`, `EVP_CIPHER_*`, `EVP_KDF_*`), RAND, ERR.
  - HPKE metadata/util helpers from `internal/hpke_util.h`.
  - Core constants/macros from `openssl/hpke.h` and internal headers.
- Integration role:
  - Acts as orchestrator between algorithm metadata tables (`hpke_util.c`) and generic provider-backed crypto primitives (KEM/KDF/AEAD).
  - Implements API-level safety checks and one-time state transitions (single encap/decap per context, role-gated operations).
- Risks:
  - State-machine sensitivity: misordered calls (e.g., seal/open before encap/decap) are rejected; callers must manage lifecycle correctly.
  - Sequence-number handling: sender cannot set sequence, receiver can; wrong receiver sequence may break decryption semantics.
  - Fixed temp buffer strategy (`OSSL_HPKE_MAXSIZE`) relies on current parameter bounds; future larger suites would need audit.
  - Error-path hygiene is mostly careful (`OPENSSL_cleanse`/`clear_free`), but security depends on all callers respecting API contracts.
- Study notes:
  - Read in this order for comprehension: context struct → `OSSL_HPKE_CTX_new/free` → `hpke_encap/decap` → `hpke_do_middle` → `seal/open` → `export`.
  - `OSSL_HPKE_get_grease_value` is notable for generating syntactically valid-looking grease `enc` plus random ciphertext bytes.

## FILE: `sources/security/openssl/crypto/hpke/hpke_util.c`
- Purpose: HPKE support layer with suite metadata tables, lookup/parsing helpers, and RFC 9180 labeled HKDF primitives.
- Important symbols/configuration:
  - Metadata tables:
    - `hpke_kem_tab`, `hpke_kdf_tab`, `hpke_aead_tab` define supported algorithms and size parameters.
    - Conditional compilation gates support (`OPENSSL_NO_EC`, `OPENSSL_NO_ECX`, `OPENSSL_NO_CHACHA`, `OPENSSL_NO_POLY1305`).
  - Lookup/random helpers:
    - `ossl_HPKE_*_find_id`, `ossl_HPKE_*_find_random`, `ossl_HPKE_KEM_INFO_find_curve`.
  - HKDF helpers:
    - `kdf_derive`, `ossl_hpke_kdf_extract`, `ossl_hpke_kdf_expand`.
    - `ossl_hpke_labeled_extract` / `ossl_hpke_labeled_expand` implement RFC label formatting (`"HPKE-v1"` prefix + suite/label/info composition).
  - Suite string parsing:
    - `ossl_hpke_str2suite` with synonym tables for names/hex/decimal forms, strict delimiter counting.
- Dependencies:
  - EVP KDF and OSSL_PARAM APIs.
  - Internal `WPACKET` for deterministic binary concatenation of labeled HKDF inputs.
  - OpenSSL randomness helper `ossl_rand_uniform_uint32`.
- Integration role:
  - Supplies algorithm capabilities and parameter sizing consumed by `hpke.c`.
  - Centralizes RFC-conformant labeled HKDF encoding so main HPKE flow does not duplicate binary framing logic.
  - Provides CLI/config-friendly suite parsing via `ossl_hpke_str2suite`.
- Risks:
  - Table maintenance risk: comments explicitly require synonym table updates whenever IANA codepoint tables change.
  - Build-flag variance can remove algorithms, changing runtime suite availability.
  - `ossl_hpke_str2suite` max length/delimiter strictness can reject otherwise plausible input formats.
- Study notes:
  - For extension work, update metadata and synonym tables together.
  - For interoperability debugging, inspect `ossl_hpke_labeled_extract/expand` first; label framing errors there propagate across all modes.

