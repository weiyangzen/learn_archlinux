# Research: sources/security/openssl/providers/implementations/exchange/ecdh_exch.inc.in

Source group: `group-027047-3d2507b1602e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/providers/implementations/exchange/build.info`

- **Purpose:** Build wiring for provider key-exchange implementations (DH, ECDH, ECX, KDF) into `libdefault.a` and `libfips.a`.
- **Important symbols/config:**
  - Per-algorithm goals: `$DH_GOAL`, `$ECDH_GOAL`, `$ECX_GOAL`, `$KDF_GOAL`.
  - Feature gates via `disabled{...}` for `dh`, `ec`, `ecx`, `asm`.
  - Arch-specific macro plumbing for EC asm (`$ECDEF_s390x=S390X_EC_ASM`, selected through `$target{asm_arch}`).
- **Dependencies:** OpenSSL unified build system conditionals and provider archive targets.
- **Integration role:** Decides which exchange source files are compiled and what compile-time defines are attached (notably ECX/ECDH related macro path).
- **Risks:** Mis-set `disabled` flags or arch macro selection can silently exclude algorithms or skip asm paths; FIPS/default parity depends on both goals staying aligned.
- **Study notes:** This file is the first place to check when an exchange implementation appears “missing” at runtime.

### FILE: `sources/security/openssl/providers/implementations/exchange/dh_exch.c`

- **Purpose:** Provider-side DH key exchange implementation with optional X9.42 ASN.1 KDF and FIPS indicator checks.
- **Important symbols/config:**
  - `PROV_DH_CTX` holds `DH *dh`, `DH *dhpeer`, `pad`, KDF fields (`kdf_type`, `kdf_md`, `kdf_ukm`, `kdf_outlen`, `kdf_cekalg`), and FIPS indicator state.
  - `enum kdf_type`: `PROV_DH_KDF_NONE`, `PROV_DH_KDF_X9_42_ASN1`.
  - Dispatch table: `ossl_dh_keyexch_functions`.
  - Param handling via generated decoder structs/functions from `dh_exch.inc`.
- **Dependencies:** Low-level DH (`DH_compute_key`, `DH_compute_key_padded`, `DH_size`), FFC parameter compare, EVP digest fetch, provider/FIPS utility APIs, `ossl_dh_kdf_X9_42_asn1`.
- **Integration role:** Implements KEYEXCH hooks (`newctx/init/set_peer/derive/...`) used by EVP/provider framework for DH agreements.
- **Risks:**
  - KDF mode requires consistent digest/output/cekalg settings; incomplete params can fail derive.
  - XOF digests explicitly rejected.
  - Peer/domain mismatch fails hard (`PROV_R_MISMATCHING_DOMAIN_PARAMETERS`).
  - FIPS paths can reject key sizes/digests unless unapproved indicators are allowed.
- **Study notes:** `dh_derive()` is mode switch; plain derive respects `pad`, X9.42 path derives padded secret first, then KDFs it. Memory ownership/refcounting in `dupctx` is careful and worth mirroring in related code.

### FILE: `sources/security/openssl/providers/implementations/exchange/dh_exch.inc.in`

- **Purpose:** Template generating typed OSSL_PARAM decoders for DH set/get context params.
- **Important symbols/config:**
  - `produce_param_decoder('dh_set_ctx_params', ...)` includes pad, KDF type/digest/props/outlen/ukm, `OSSL_KDF_PARAM_CEK_ALG`, plus FIPS override params.
  - `produce_param_decoder('dh_get_ctx_params', ...)` exposes KDF fields + FIPS approved indicator.
- **Dependencies:** Perl template utility `OpenSSL::paramnames`.
- **Integration role:** Reduces repetitive parameter parsing and keeps param schema synchronized with `dh_exch.c`.
- **Risks:** Schema drift between template and C logic can cause silent param rejection or inaccessible controls.
- **Study notes:** FIPS-only entries are tagged in decoder definitions, clarifying which controls are conditional.

### FILE: `sources/security/openssl/providers/implementations/exchange/ecdh_exch.c`

- **Purpose:** Provider ECDH implementation with cofactor-mode control, optional X9.63 KDF, derive-to-secret-key helper, and FIPS checks.
- **Important symbols/config:**
  - `PROV_ECDH_CTX` contains private/peer `EC_KEY`, `cofactor_mode` (`-1/0/1`), KDF fields, FIPS indicator state.
  - `enum kdf_type`: `PROV_ECDH_KDF_NONE`, `PROV_ECDH_KDF_X9_63`.
  - Dispatch table `ossl_ecdh_keyexch_functions` includes `OSSL_FUNC_KEYEXCH_DERIVE_SKEY`.
- **Dependencies:** EC low-level APIs (`ECDH_compute_key`, `EC_GROUP_cmp`, flags/cofactor APIs), EVP digest fetch, `ossl_ecdh_kdf_X9_63`, provider/FIPS indicator helpers.
- **Integration role:** Main EC key agreement provider path for EVP key exchange operations; supports both raw shared secret and KDF-expanded secret.
- **Risks:**
  - Domain parameter mismatch blocks peer setup.
  - Cofactor behavior is nuanced; mode override may duplicate key and alter flags transiently.
  - In FIPS mode, curves with non-1 cofactor may require cofactor ECDH or explicit unapproved allowance.
  - XOF digests rejected for KDF.
- **Study notes:** `ecdh_plain_derive()` contains the most security-sensitive branching (cofactor handling + FIPS enforcement). `ecdh_derive_skey()` is integration-critical for workflows expecting an imported secret-key object.

### FILE: `sources/security/openssl/providers/implementations/exchange/ecdh_exch.inc.in`

- **Purpose:** Param-decoder template for ECDH context set/get schemas.
- **Important symbols/config:**
  - Set params include cofactor mode, KDF knobs, and three FIPS check toggles (`key`, `digest`, `cofactor`).
  - Get params expose cofactor mode, KDF state, and approved indicator.
- **Dependencies:** `OpenSSL::paramnames` decoder generation.
- **Integration role:** Defines the contract between external OSSL_PARAM callers and `ecdh_exch.c`.
- **Risks:** Wrong type mapping (e.g., `octet_string` vs `octet_ptr`) would break caller expectations.
- **Study notes:** Presence of dedicated cofactor FIPS param indicates policy is independently controllable from key/digest checks.

### FILE: `sources/security/openssl/providers/implementations/exchange/ecx_exch.c`

- **Purpose:** Provider key exchange for X25519/X448 (ECX family), minimal state machine with optional FIPS approved-indicator export.
- **Important symbols/config:**
  - `PROV_ECX_CTX` with fixed `keylen`, private `ECX_KEY *key`, peer `ECX_KEY *peerkey`.
  - Shared init/derive for both algorithms; algorithm-specific constructors (`x25519_newctx`, `x448_newctx`) set key length.
  - Dispatch tables: `ossl_x25519_keyexch_functions`, `ossl_x448_keyexch_functions`.
- **Dependencies:** `crypto/ecx.h` internals (`ossl_ecx_compute_key`, refcount/free helpers), provider runtime checks, FIPS callback utilities.
- **Integration role:** Lightweight keyexch endpoint for modern Montgomery curves in provider framework.
- **Risks:**
  - Type/keylen mismatch returns internal error.
  - No explicit peer/domain compare beyond key length (appropriate for ECX, but less diagnostic detail).
  - FIPS get-params currently returns `approved = 0` placeholder behavior in this snippet, so indicator semantics may be conservative/incomplete.
- **Study notes:** Simpler than DH/ECDH: no KDF, no tunable ctx params besides FIPS indicator export surface.

### FILE: `sources/security/openssl/providers/implementations/exchange/ecx_exch.inc.in`

- **Purpose:** Generates decoder for ECX get-ctx params.
- **Important symbols/config:** Only `OSSL_ALG_PARAM_FIPS_APPROVED_INDICATOR` (`ind`, `int`, `fips`).
- **Dependencies:** `OpenSSL::paramnames`.
- **Integration role:** Enables typed parsing in `ecx_get_ctx_params` when FIPS module is built.
- **Risks:** Narrow schema means no runtime knobs; any future expansion must update both template and C.
- **Study notes:** Confirms ECX path intentionally keeps ctx param surface minimal.

### FILE: `sources/security/openssl/providers/implementations/exchange/kdf_exch.c`

- **Purpose:** Adapts selected KDFs (`TLS1-PRF`, `HKDF`, `SCRYPT`) behind KEYEXCH interface so “exchange” derive operation is delegated to an EVP_KDF context.
- **Important symbols/config:**
  - `PROV_KDF_CTX` holds provider ctx, `EVP_KDF_CTX *kdfctx`, and `KDF_DATA *kdfdata`.
  - Constructor macros `KDF_NEWCTX`, and dispatch generator macros for set/gettable params and function tables.
  - Dispatch exports: `ossl_kdf_tls1_prf_keyexch_functions`, `ossl_kdf_hkdf_keyexch_functions`, `ossl_kdf_scrypt_keyexch_functions`.
- **Dependencies:** EVP KDF fetch/context APIs, provider `KDF_DATA` ownership helpers, core KEYEXCH dispatch contract.
- **Integration role:** Bridges KDF key material objects into a uniform derive API used by provider key exchange framework.
- **Risks:**
  - `EVP_KDF_fetch` at runtime can fail if algorithm/provider availability mismatches.
  - Output sizing depends on `EVP_KDF_CTX_get_kdf_size`; variable-size KDFs require caller-provided `outlen`.
  - Context-param pass-through means validation is delegated to each KDF implementation.
- **Study notes:** This file is primarily an adapter layer; cryptographic behavior lives in underlying KDF implementations, not here.

