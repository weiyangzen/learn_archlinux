# Research: sources/security/openssl/crypto/lms/lms_pubkey_decode.c

Source group: `group-026882-2a701788c7e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/lms/build.info`

- **Purpose:** Build wiring for OpenSSL LMS verification components into `libcrypto` and FIPS provider archive.
- **Important symbols/config:**
  - `LIBS=../../libcrypto`
  - `$COMMON` source list: `lms_params.c`, `lms_pubkey_decode.c`, `lms_key.c`, `lm_ots_params.c`, `lm_ots_verify.c`, `lms_sig.c`, `lms_sig_decoder.c`, `lms_verify.c`
  - Conditional gate: `IF[{- !$disabled{'lms'} -}]`
- **Dependencies:** OpenSSL unified build metadata syntax; `lms` feature toggle.
- **Integration role:** Central switch that includes LMS code in both standard crypto and FIPS build products when enabled.
- **Risks:** Feature silently absent if `lms` is disabled; source list drift can cause link/runtime feature gaps.
- **Study notes:** This is the authoritative module membership list for LMS in this tree.

---

## `sources/security/openssl/crypto/lms/lm_ots_params.c`

- **Purpose:** Defines LM-OTS parameter registry and checksum routine used by LM-OTS verification.
- **Important symbols/config:**
  - Static table `lm_ots_params[]` maps OTS type IDs to `(n, w, p, ls, digestname)` per SP800-208.
  - `ossl_lm_ots_params_get(uint32_t ots_type)` performs linear lookup.
  - `ossl_lm_ots_params_checksum(...)` computes RFC 8554 checksum: sum of `(2^w-1 - coef)` then left-shift by `ls`.
- **Dependencies:** `crypto/lms.h`, `crypto/lms_sig.h`, `crypto/lms_util.h`; helper `lms_ots_coef`.
- **Integration role:** Provides canonical LM-OTS parameterization consumed by key decode, signature decode, and verify paths.
- **Risks:** Digest naming compromise for SHAKE-256/192 variants (`"SHAKE-256"` reused) could cause confusion in fetch/selection logic if caller assumes strict naming.
- **Study notes:** `bytes = 8*n/w` and `w`-dependent bounds are critical to checksum correctness.

---

## `sources/security/openssl/crypto/lms/lm_ots_verify.c`

- **Purpose:** Implements LM-OTS candidate public key reconstruction from signature+message (RFC 8554 alg. 4b).
- **Important symbols/config:**
  - Public entry: `ossl_lm_ots_compute_pubkey(...)`.
  - Internal finalizer: `lm_ots_compute_pubkey_final(...)`.
  - Domain separators: `OSSL_LMS_D_MESG`, `OSSL_LMS_D_PBLC`.
  - Counter helper: `INC16` for 16-bit big-endian chain index.
- **Dependencies:** EVP digest APIs, byteorder store helpers, LM/LMS structs, `lms_ots_coef`, checksum function.
- **Integration role:** First cryptographic stage in full LMS verification; outputs `Kc` consumed by LMS tree-path verification.
- **Risks:** Heavy nested loops (`p` up to 265, chain steps up to `2^w-1`) are computational hot spots; correctness relies on strict context-copy sequencing (`ctxIq` snapshots).
- **Study notes:** Function assumes `sig->params == pub`; mismatch fails early, preventing cross-parameter verification misuse.

---

## `sources/security/openssl/crypto/lms/lms_key.c`

- **Purpose:** LMS key object lifecycle + basic key property/equality helpers.
- **Important symbols/config:**
  - Allocation/free: `ossl_lms_key_new`, `ossl_lms_key_free`.
  - Validation/introspection: `ossl_lms_key_equal`, `ossl_lms_key_valid`, `ossl_lms_key_has`.
  - Size/security helpers: `ossl_lms_key_get_pub_len`, `ossl_lms_key_get_collision_strength_bits`, `ossl_lms_key_get_sig_len`.
- **Dependencies:** `crypto/lms.h`, OpenSSL alloc APIs, `OSSL_KEYMGMT_SELECT_*`.
- **Integration role:** Used by keymgmt/decoder/verification flow as the in-memory anchor for LMS public-key metadata and bytes.
- **Risks:** `get_pub_len`/`get_sig_len` dereference params; unsafe if called before decode/init. Equality compares parameter-pointer identity (not deep param structs), which is fine with canonical static tables but coupling is implicit.
- **Study notes:** Private-key path intentionally unsupported in this file (`SELECT_PRIVATE_KEY` returns false/invalid).

---

## `sources/security/openssl/crypto/lms/lms_params.c`

- **Purpose:** Defines LMS parameter registry and type lookup.
- **Important symbols/config:**
  - Static `lms_params[]` entries include `(lms_type, digestname, n, h, strength)` across SHA256/SHAKE variants.
  - `ossl_lms_params_get(uint32_t lms_type)` linear lookup.
- **Dependencies:** `crypto/lms.h`.
- **Integration role:** Canonical LMS parameter source for pubkey decode and verification sizing/range checks.
- **Risks:** Same naming caveat style as OTS side for SHAKE-256/192 semantics; table-driven correctness is single point of failure.
- **Study notes:** `h` directly drives tree size and `q` bounds (`1 << h`) in signature decode/verify.

---

## `sources/security/openssl/crypto/lms/lms_pubkey_decode.c`

- **Purpose:** Decodes LMS public key XDR bytes into `LMS_KEY`.
- **Important symbols/config:**
  - Length probe: `ossl_lms_pubkey_length`.
  - Internal parser: `lms_pubkey_from_pkt`.
  - Public decode/load: `ossl_lms_pubkey_decode`, `ossl_lms_pubkey_from_params`.
  - Enforces format: `lms_type[4] || ots_type[4] || I[16] || K[n]`.
  - Enforces digest-family compatibility via `HASH_NOT_MATCHED`.
- **Dependencies:** `PACKET` API, param lookup functions, OpenSSL memdup/free, OSSL_PARAM type checks.
- **Integration role:** Entry point for importing raw LMS public keys into provider/keymgmt structures used by verify.
- **Risks:** Uses shallow internal pointers (`Id`, `K`) into `encoded` buffer; lifetime tied to `pub.encoded` memory. Any future refactor must preserve ownership invariants.
- **Study notes:** Rejects trailing bytes; strict parse aids robustness against malformed key blobs.

---

## `sources/security/openssl/crypto/lms/lms_sig.c`

- **Purpose:** Minimal constructor/destructor for `LMS_SIG`.
- **Important symbols/config:** `ossl_lms_sig_new`, `ossl_lms_sig_free`.
- **Dependencies:** `crypto/lms_sig.h`, OpenSSL alloc/free.
- **Integration role:** Utility used by signature decoder and verify workflow.
- **Risks:** Object itself freed, but parsed signature fields are shallow references elsewhere; ownership expectations must remain clear.
- **Study notes:** Intentionally simple; semantics depend on decoder’s buffer-lifetime contract.

---

## `sources/security/openssl/crypto/lms/lms_sig_decoder.c`

- **Purpose:** Parses LMS signature bytes into structured `LMS_SIG` for verification.
- **Important symbols/config:**
  - Core parser: `ossl_lms_sig_from_pkt`.
  - Wrapper: `ossl_lms_sig_decode`.
  - Validates:
    - `q` leaf index
    - OTS type equals pubkey’s OTS type
    - LMS type equals pubkey’s LMS type
    - hash-family match
    - `q < 2^h`
    - no trailing bytes
  - Signature layout includes `C`, `y`, and `paths`.
- **Dependencies:** `PACKET` API, LMS/LM-OTS params from decoded pubkey, `HASH_NOT_MATCHED`.
- **Integration role:** Trusted normalization gate before cryptographic verification.
- **Risks:** Shallow-copy design means input signature buffer must outlive `LMS_SIG`; misuse can produce dangling pointers.
- **Study notes:** Parser is tightly bound to already-decoded public key metadata, preventing parameter-substitution attacks.

---

## `sources/security/openssl/crypto/lms/lms_verify.c`

- **Purpose:** Performs full LMS signature verification (RFC 8554 section 5.4.2).
- **Important symbols/config:**
  - Domain constants: `OSSL_LMS_D_PBLC`, `OSSL_LMS_D_MESG`, `OSSL_LMS_D_LEAF`, `OSSL_LMS_D_INTR`.
  - Path reducer: `lms_sig_compute_tc_from_path`.
  - Main verify: `ossl_lms_sig_verify`.
  - Flow:
    1. Compute LM-OTS candidate pubkey `Kc`.
    2. Compute leaf hash `Tc`.
    3. Walk auth path to root.
    4. Compare root to `pub->pub.K`.
- **Dependencies:** EVP digest contexts, LM-OTS compute function, byteorder helpers, `ossl_assert`, LMS params.
- **Integration role:** Final cryptographic decision point for LMS signatures in provider/libcrypto.
- **Risks:** Bit-shift bounds rely on supported `h`; if ever expanded carelessly, `1 << h` overflow risk appears. Performance scales with tree height and digest ops.
- **Study notes:** Context reuse/copy pattern (`ctx`, `ctxIq`) is deliberate to avoid repeated reinitialization while keeping prefix states consistent.

