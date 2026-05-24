# Research: sources/security/openssl/crypto/modes/xts128gb.c

Source group: `group-026892-1a589713c035`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/modes/build.info`
- **Purpose:** Build manifest for the `crypto/modes` subsystem; defines which C/ASM mode implementations are compiled into `libcrypto` and FIPS provider.
- **Important symbols/config:**
  - `$MODESASM_*` / `$MODESDEF_*` per-arch assembly sources and defines (`GHASH_ASM` mainly).
  - `IF[{- !$disabled{asm} -}]` gates all ASM paths.
  - Target-specific exclusions (e.g., IA64 GHASH disabled on VMS).
  - `SOURCE[...]` and `DEFINE[...]` duplicated for both `../../libcrypto` and `../../providers/libfips.a`.
- **Dependencies:** Perlasm generator scripts in `asm/*.pl`; architecture config via `$target{asm_arch}` and `$target{perlasm_scheme}`.
- **Integration role:** Central switchboard linking generic mode C code with optional accelerated GHASH/AES-GCM backends.
- **Risks:** Mis-set `asm_arch` or missing generated ASM can silently drop acceleration; define parity between `libcrypto` and FIPS must stay aligned.
- **Study notes:** Track how `GHASH_ASM` affects runtime dispatch in `gcm128.c`; compare `SOURCE` membership differences (`cts128.c`, `ocb128.c`, `siv128.c` excluded from FIPS list here).

---

### `sources/security/openssl/crypto/modes/cbc128.c`
- **Purpose:** Generic CBC encrypt/decrypt over 128-bit block ciphers.
- **Important symbols/config:** `CRYPTO_cbc128_encrypt`, `CRYPTO_cbc128_decrypt`, `block128_f`, `STRICT_ALIGNMENT`, `OPENSSL_SMALL_FOOTPRINT`, `size_t_aX`.
- **Dependencies:** Uses caller-provided block primitive; relies on `crypto/modes.h` typedefs.
- **Integration role:** Base CBC implementation reused directly and by CTS wrappers.
- **Risks:** No padding/authentication; callers must enforce message formatting and integrity. In-place decrypt path is subtle and stateful (`ivec` updates block-by-block).
- **Study notes:** Compare split fast paths (`in!=out`, alignment) vs tail handling for partial final block behavior.

---

### `sources/security/openssl/crypto/modes/ccm128.c`
- **Purpose:** CCM authenticated encryption/decryption (CTR + CBC-MAC composition) for 128-bit block ciphers.
- **Important symbols/config:** `CRYPTO_ccm128_init/setiv/aad/encrypt/decrypt/tag`, `*_ccm64` stream variants, `ctr64_inc`, `ctr64_add`, `M`/`L` encoded in nonce flags.
- **Dependencies:** `CCM128_CONTEXT`, `block128_f`, optional `ccm128_f` stream accelerator.
- **Integration role:** Mode core used by EVP CCM ciphers; handles nonce formatting, AAD length encoding, MAC accumulation, payload processing.
- **Risks:** Strict API sequencing required (`setiv` + optional `aad` before data). Length mismatch returns `-1`; block count overflow returns `-2`. Tag check is separate via `CRYPTO_ccm128_tag`.
- **Study notes:** Pay attention to 64-bit length encoding branches and `ctx->blocks` limit (`2^61`) enforcement.

---

### `sources/security/openssl/crypto/modes/cfb128.c`
- **Purpose:** CFB mode implementations for 128-bit feedback size plus CFB1/CFB8 helpers.
- **Important symbols/config:** `CRYPTO_cfb128_encrypt`, `CRYPTO_cfb128_1_encrypt`, `CRYPTO_cfb128_8_encrypt`, internal `cfbr_encrypt_block`, `*num` carry state.
- **Dependencies:** `block128_f`; alignment/footprint compile options.
- **Integration role:** Stateful stream-like transform used by EVP CFB variants.
- **Risks:** `*num` must be preserved correctly across calls; no integrity protection; bit-level CFB1 path is slow and mutates output bits in-place.
- **Study notes:** Decrypt path updates `ivec` with ciphertext bytes, while encrypt path updates with produced ciphertext (`ivec[n] ^= in`).

---

### `sources/security/openssl/crypto/modes/ctr128.c`
- **Purpose:** Generic CTR-mode keystream XOR, including optimized batched `ctr32` callback mode.
- **Important symbols/config:** `CRYPTO_ctr128_encrypt`, `CRYPTO_ctr128_encrypt_ctr32`, `ctr128_inc`, `ctr96_inc`, `GETU32/PUTU32`.
- **Dependencies:** `block128_f` and optional `ctr128_f` backend.
- **Integration role:** Shared CTR core used directly and by higher AEAD constructions.
- **Risks:** Explicitly does **not** guard counter overflow into non-counter IV bits; caller must define IV/counter partition correctly.
- **Study notes:** `*num` + `ecount_buf` permit streaming partial-block continuation; `ctr32` path includes overflow-aware chunk limiting.

---

### `sources/security/openssl/crypto/modes/cts128.c`
- **Purpose:** Ciphertext stealing (CTS) wrappers around CBC, covering RFC-style and NIST-style variants.
- **Important symbols/config:** `CRYPTO_cts128_*`, `CRYPTO_nistcts128_*`, both `*_block` and generic-`cbc128_f` variants; `CBC_HANDLES_TRUNCATED_IO` conditional behavior.
- **Dependencies:** `CRYPTO_cbc128_encrypt/decrypt` or caller `cbc128_f`.
- **Integration role:** Enables CBC encryption/decryption of non-multiple-of-block messages without padding expansion.
- **Risks:** CTS has multiple incompatible specs; wrong variant causes interoperability failures. Requires `len > 16` (or `>=16` for NIST encrypt/decrypt entrypoints).
- **Study notes:** Key distinction is handling/order of final two blocks and residue placement.

---

### `sources/security/openssl/crypto/modes/gcm128.c`
- **Purpose:** Full GCM AEAD core: GHASH, CTR encryption/decryption, AAD handling, tag finalize/verify, context lifecycle.
- **Important symbols/config:**
  - Core APIs: `CRYPTO_gcm128_init/setiv/aad/encrypt/decrypt/*_ctr32/finish/tag/new/release`.
  - GHASH machinery: `gcm_init_4bit`, `gcm_gmult_4bit`, `gcm_ghash_4bit`, `GHASH_CHUNK`.
  - Runtime dispatch: `gcm_get_funcs` selects x86/ARM/SPARC/PPC/RISC-V ASM paths by CPU caps.
  - Compile gates: `GHASH_ASM`, `OPENSSL_SMALL_FOOTPRINT`, endian/bswap macros.
- **Dependencies:** `block128_f`, optional `ctr128_f`, architecture capability globals/macros, build-time ASM objects from `build.info`.
- **Integration role:** Primary authenticated mode backend for AES-GCM and related EVP/provider implementations.
- **Risks:** Complex state machine (`ares`, `mres`, buffered GHASH) and strict length bounds (`AAD <= 2^61 bits`, ciphertext <= `(2^36 - 32)` bytes). Misuse (wrong call order/tag handling) breaks security.
- **Study notes:** Critical to understand when GHASH is deferred/buffered vs immediate, and how `setiv` differs for 96-bit vs non-96-bit IVs.

---

### `sources/security/openssl/crypto/modes/ocb128.c`
- **Purpose:** OCB authenticated encryption mode implementation (if `OPENSSL_NO_OCB` not set).
- **Important symbols/config:** `CRYPTO_ocb128_new/init/copy_ctx/setiv/aad/encrypt/decrypt/finish/tag/cleanup`, internal `ocb_ntz`, `ocb_double`, dynamic `L_i` table via `ocb_lookup_l`.
- **Dependencies:** Block encrypt/decrypt functions and optional `ocb128_f` stream fast path; OpenSSL alloc/cleanse APIs.
- **Integration role:** Provides OCB AEAD core used by EVP OCB ciphers.
- **Risks:** IV length restricted to 1..15 bytes and tag length 1..16 bytes. Dynamic L-table growth can fail allocation. Correct final-call semantics for partial AAD/data blocks are required.
- **Study notes:** Performance path uses `ctx->stream` when block counts fit `size_t`; otherwise scalar block loop.

---

### `sources/security/openssl/crypto/modes/ofb128.c`
- **Purpose:** OFB stream-mode transform over 128-bit block ciphers.
- **Important symbols/config:** `CRYPTO_ofb128_encrypt`, `*num` state, `STRICT_ALIGNMENT`/`OPENSSL_SMALL_FOOTPRINT` fast paths.
- **Dependencies:** `block128_f`.
- **Integration role:** EVP OFB backend for incremental stream-like encryption/decryption (same function both directions).
- **Risks:** No integrity/authentication; `*num` misuse corrupts keystream position.
- **Study notes:** OFB mutates `ivec` only through block re-encryption, not ciphertext feedback (contrast with CFB).

---

### `sources/security/openssl/crypto/modes/siv128.c`
- **Purpose:** AES-SIV-style misuse-resistant AEAD core (S2V + CTR), behind `OPENSSL_NO_SIV`.
- **Important symbols/config:**
  - APIs: `ossl_siv128_new/init/copy_ctx/aad/encrypt/decrypt/finish/set_tag/get_tag/cleanup/speed`.
  - Internal math helpers: endian-safe word access, `siv128_dbl` in GF(2^128), `siv128_do_s2v_p`.
  - Uses CMAC via fetched `EVP_MAC` and CTR cipher context.
- **Dependencies:** EVP (`EVP_CIPHER_CTX`, `EVP_MAC_CTX`), core params (`OSSL_MAC_PARAM_*`), `crypto/siv.h`.
- **Integration role:** Provider/internal SIV mode implementation, combining associated data into synthetic IV then CTR encrypt/decrypt.
- **Risks:** Enforces one crypto op per setup (`crypto_ok` guard) unless speed override; tag length fixed to 16 bytes; decrypt failure wipes plaintext buffer.
- **Study notes:** Key split is implicit: `EVP_EncryptInit_ex(... key + klen ...)` uses second half for CTR, while CMAC uses `key` with length `klen`.

---

### `sources/security/openssl/crypto/modes/wrap128.c`
- **Purpose:** Key wrap/unwrap primitives for RFC 3394 and RFC 5649 (with padding).
- **Important symbols/config:** `CRYPTO_128_wrap/unwrap/wrap_pad/unwrap_pad`, internal `crypto_128_unwrap_raw`, `default_iv`, `default_aiv`, `CRYPTO128_WRAP_MAX`.
- **Dependencies:** `block128_f`, `CRYPTO_memcmp`, `OPENSSL_cleanse`.
- **Integration role:** Generic 128-bit block-cipher wrapping engine used by AES key wrap variants.
- **Risks:** Strict input-size constraints; unwrap must validate IV/AIV and padding bytes or plaintext is cleansed and rejected.
- **Study notes:** RFC 5649 special-case for 8-byte padded plaintext uses single-block ECB-style operation.

---

### `sources/security/openssl/crypto/modes/xts128.c`
- **Purpose:** XTS mode for storage encryption (IEEE P1619-style), including ciphertext stealing for partial final block.
- **Important symbols/config:** `CRYPTO_xts128_encrypt`, `XTS128_CONTEXT` with `block1/block2` and `key1/key2`, endian-specific tweak multiplication by `x` in GF(2^128).
- **Dependencies:** Two block-cipher keys/schedules (data key and tweak key).
- **Integration role:** Core XTS backend used by EVP XTS ciphers.
- **Risks:** Rejects `len < 16`; partial-block handling differs for enc/dec and is easy to misuse; no authentication.
- **Study notes:** Decrypt path pre-adjusts `len` when ciphertext stealing is present (`len % 16`).

---

### `sources/security/openssl/crypto/modes/xts128gb.c`
- **Purpose:** GB/T-style XTS variant implementation (`ossl_crypto_xts128gb_encrypt`) with different tweak update rule (right-shift / `0xe1` reduction form).
- **Important symbols/config:** Same context contract as XTS; tweak update logic diverges from `xts128.c`.
- **Dependencies:** `XTS128_CONTEXT`, endian helpers/macros.
- **Integration role:** Regional/algorithm-profile-specific XTS backend alongside standard XTS.
- **Risks:** Interop hazard if mixed with standard XTS due to different GF evolution; same no-authentication caveat.
- **Study notes:** Compare tweak-step code directly with `CRYPTO_xts128_encrypt` to understand functional difference and why both exist.

