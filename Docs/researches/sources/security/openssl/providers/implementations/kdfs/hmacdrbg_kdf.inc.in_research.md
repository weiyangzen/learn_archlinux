# Research: sources/security/openssl/providers/implementations/kdfs/hmacdrbg_kdf.inc.in

Source group: `group-027049-d296001d2484`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/providers/implementations/kdfs/argon2.c`
- **Purpose:** Full provider-side Argon2d/Argon2i/Argon2id KDF implementation (RFC 9106), including memory filling, addressing, and finalization.
- **Important symbols/config:** `KDF_ARGON2`, `BLOCK`, `ARGON2_TYPE`, bounds macros (lanes/threads/memory/time/salt/outlen), `early_clean`, version switch (`0x10` vs `0x13`), dispatch tables `ossl_kdf_argon2{d,i,id}_functions`.
- **Dependencies:** EVP fetch of `blake2b512` and `blake2bmac`; provider thread API (`ossl_crypto_thread_*`); generated decoder from `argon2.inc`; secure allocators (`OPENSSL_secure_calloc`) for non-Argon2d.
- **Integration role:** Exposes three KDF algorithms through provider dispatch; parameter decoding is centralized through generated `argon2_*_ctx_params_decoder`.
- **Risks:** Very high CPU/RAM settings can be abusive; multi-thread path depends on available provider thread pool; context `get_ctx_params` returns `-2` (nonstandard success semantics for callers expecting `1`); Argon2d uses non-secure memory by design.
- **Study notes:** Track how `size_param` is used to distinguish “user requested too small output” vs implicit outlen change; `early_clean` only clears password/secret after prehash, not salt/ad.

### `sources/security/openssl/providers/implementations/kdfs/argon2.inc.in`
- **Purpose:** Template generating typed OSSL_PARAM decoders for Argon2 set/get context params.
- **Important symbols/config:** Maps password/salt/secret/ad, size/iter/threads/lanes/memcost, early-clean flag, version, properties.
- **Dependencies:** `OpenSSL::paramnames::produce_param_decoder` build-time generator.
- **Integration role:** Produces `argon2.inc` consumed by `argon2.c` for strict param parsing.
- **Risks:** Decoder schema is authoritative; any param type mismatch here breaks runtime API compatibility.
- **Study notes:** `get` side only exposes `OSSL_KDF_PARAM_SIZE`.

### `sources/security/openssl/providers/implementations/kdfs/build.info`
- **Purpose:** Build wiring for all KDF sources and which provider libraries each lands in.
- **Important symbols/config:** `*_GOAL` variables; `SOURCE[$...]=...`; conditional `IF[{- !$disabled{...} -}]`.
- **Dependencies:** OpenSSL unified build system (`build.info` templating).
- **Integration role:** Determines algorithm availability in default/fips/legacy providers.
- **Risks:** Misassignment changes runtime algorithm availability and FIPS surface.
- **Study notes:** `argon2.c` -> default only; `pbkdf1.c` and `pvkkdf.c` -> legacy; many others -> default+fips.

### `sources/security/openssl/providers/implementations/kdfs/hkdf.c`
- **Purpose:** HKDF core, fixed-digest HKDF variants, and TLS1.3 HKDF flavor.
- **Important symbols/config:** `KDF_HKDF`, modes (`EXTRACT_AND_EXPAND`, `EXTRACT_ONLY`, `EXPAND_ONLY`), limits `HKDF_MAXINFO`/`HKDF_MAX_INFOS`, fixed digest constructors (`sha256/384/512`), TLS helpers (`prov_tls13_hkdf_expand`, `...generate_secret`).
- **Dependencies:** EVP digest + HMAC APIs, provider digest loader, generated `hkdf.inc`, FIPS indicator hooks.
- **Integration role:** Exposes multiple dispatch tables: generic HKDF, fixed-digest HKDF, TLS1.3 KDF.
- **Risks:** Uses deprecated low-level HMAC internals (intentionally); mode and digest misconfiguration are common failure points; fixed-digest variants must reject digest override params.
- **Study notes:** `info` can be provided in multiple params and gets concatenated; TLS1.3 path forbids `EXTRACT_AND_EXPAND`.

### `sources/security/openssl/providers/implementations/kdfs/hkdf.inc.in`
- **Purpose:** Generates decoder structs/lists for HKDF, fixed-digest HKDF, TLS1.3 HKDF, and get params.
- **Important symbols/config:** Shared parameter sets (`@HKDF_COMMON_SET_CTX_PARAMS`, digest/info sets), explicit invalidation of digest param in fixed-digest decoder.
- **Dependencies:** build-time `produce_param_decoder`.
- **Integration role:** Single schema source consumed by `hkdf.c`.
- **Risks:** Decoder definitions encode API contract (including FIPS indicator params).
- **Study notes:** `OSSL_KDF_PARAM_MODE` decoded as both string and int.

### `sources/security/openssl/providers/implementations/kdfs/hmacdrbg_kdf.c`
- **Purpose:** Wraps provider HMAC-DRBG as a KDF derive interface.
- **Important symbols/config:** `KDF_HMAC_DRBG`, lazy initialization (`init` flag), required inputs `entropy` and `nonce`.
- **Dependencies:** `prov/hmac_drbg.h` primitives (`ossl_drbg_hmac_init/generate`), provider digest/mac loaders, generated `hmacdrbg_kdf.inc`.
- **Integration role:** Exposes `ossl_kdf_hmac_drbg_functions` for deterministic key stream derivation from DRBG state.
- **Risks:** Stateful output across derives can surprise callers; missing digest/mac/entropy/nonce yields runtime failure; no reseed API besides parameter reset.
- **Study notes:** `set_ctx_params` resets `init` when entropy/nonce changes.

### `sources/security/openssl/providers/implementations/kdfs/hmacdrbg_kdf.inc.in`
- **Purpose:** Param decoder template for HMAC-DRBG KDF set/get.
- **Important symbols/config:** Settable: properties, digest, entropy, nonce. Gettable: mac, digest.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Generates typed decoders used directly in `hmacdrbg_kdf.c`.
- **Risks:** Param naming/type is strict; callers must match exactly.
- **Study notes:** No size param; output size is caller-controlled by derive length.

### `sources/security/openssl/providers/implementations/kdfs/ikev2kdf.c`
- **Purpose:** IKEv2 KDF for `GEN`, `DKM`, `REKEY` workflows (SP800-135 / RFC 7296).
- **Important symbols/config:** `KDF_IKEV2KDF`, secret/nonce/SPI/sk_d/seed buffers; secret padding to approved DH/ECDH group lengths; mode enum values from EVP.
- **Dependencies:** EVP MAC/HMAC, provider digest loader, generated `ikev2kdf.inc`.
- **Integration role:** Provides IKEv2-specific derive semantics and mode-driven parameter combinations.
- **Risks:** DKM branch matrix is complex and easy to misconfigure; secret is mutated (left-padded) in context; digest acceptance limited to SHA1/SHA2 family.
- **Study notes:** Nonces are mandatory and constrained to 8..256 bytes; DKM output length is bounded.

### `sources/security/openssl/providers/implementations/kdfs/ikev2kdf.inc.in`
- **Purpose:** Decoder template for IKEv2 set/get params.
- **Important symbols/config:** Digest/properties, NI/NR, SPII/SPIR, seed key, SK_d key, secret, mode.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Defines public parameter contract for `ikev2kdf.c`.
- **Risks:** `mode` is `int32`; mismatch from callers fails decode.
- **Study notes:** `get` currently exposes only derived size.

### `sources/security/openssl/providers/implementations/kdfs/kbkdf.c`
- **Purpose:** KBKDF per SP800-108 counter and feedback modes, supporting HMAC/CMAC/KMAC.
- **Important symbols/config:** `KBKDF`, `COUNTER/FEEDBACK`, counter width `r` (8/16/24/32), `use_l`, `use_separator`, `is_kmac`.
- **Dependencies:** EVP MAC framework, provider MAC loader, generated `kbkdf.inc`, FIPS indicator/key-size hooks.
- **Integration role:** Generic NIST KBKDF provider implementation with algorithm-specific MAC backend selection.
- **Risks:** Output-size/counter overflow constraints matter; wrong MAC type rejected; `ctx_init` setup failures manifest as “missing MAC”-style errors.
- **Study notes:** KMAC path uses custom string from label and bypasses SP800-108 loop implementation.

### `sources/security/openssl/providers/implementations/kdfs/kbkdf.inc.in`
- **Purpose:** KBKDF parameter decoder template.
- **Important symbols/config:** Multi-info support, salt/key/seed/digest/cipher/mac/mode/propq, `use_l`, separator flag, counter bits `r`, FIPS key check.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Feeds typed decode structs used by `kbkdf_set_ctx_params/get_ctx_params`.
- **Risks:** Decoder types enforce ABI (e.g., `mode` is UTF-8 string values `"counter"`/`"feedback"`).
- **Study notes:** `get` supports size + FIPS approved indicator.

### `sources/security/openssl/providers/implementations/kdfs/krb5kdf.c`
- **Purpose:** Kerberos KDF (RFC 3961) with n-folding and block-cipher-based expansion.
- **Important symbols/config:** `KRB5KDF_CTX`, `KRB5KDF(...)`, `n_fold`, 3DES key fixup (`fixup_des3_key`) for DES-specific random-to-key behavior.
- **Dependencies:** EVP cipher APIs, provider cipher loader, optional deprecated DES parity helper, generated `krb5kdf.inc`.
- **Integration role:** Provider KDF used for Kerberos-style key derivation from key + constant + cipher.
- **Risks:** Legacy cipher/DES behavior is fragile; constant length > block size fails; special 3DES output-size exception (21 vs 24 bytes) is easy to misuse.
- **Study notes:** Reinitializes cipher each block per RFC behavior.

### `sources/security/openssl/providers/implementations/kdfs/krb5kdf.inc.in`
- **Purpose:** Decoder template for KRB5 KDF params.
- **Important symbols/config:** Settable: properties, cipher, key, constant. Gettable: size.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Generates `krb5kdf.inc` consumed by `krb5kdf.c`.
- **Risks:** If cipher not loaded, size falls back to max key length behavior in getter.
- **Study notes:** Minimal API surface.

### `sources/security/openssl/providers/implementations/kdfs/pbkdf1.c`
- **Purpose:** Legacy PBKDF1 (RFC 8018) provider implementation plus SKEY import/derive path.
- **Important symbols/config:** `KDF_PBKDF1`, `kdf_pbkdf1_do_derive`, `kdf_pbkdf1_set_skey`, `kdf_pbkdf1_derive_skey`.
- **Dependencies:** EVP digest APIs, provider digest loader, provider secret-key APIs (`internal/skey.h`), generated `pbkdf1.inc`.
- **Integration role:** Legacy-provider password KDF and bridge to provider key-management flow.
- **Risks:** PBKDF1 output limited to digest size; no modern strength enforcement; high iter may be slow.
- **Study notes:** Explicitly handles zero-length pass/salt by allocating placeholder memory.

### `sources/security/openssl/providers/implementations/kdfs/pbkdf1.inc.in`
- **Purpose:** Decoder template for PBKDF1 params.
- **Important symbols/config:** Properties, digest, password, salt, `iter` (uint64), and gettable size.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Provides the generated decoder lists used by `pbkdf1.c`.
- **Risks:** Strict param typing; callers must pass uint64 for iteration.
- **Study notes:** API intentionally minimal.

### `sources/security/openssl/providers/implementations/kdfs/pbkdf2.c`
- **Purpose:** PBKDF2 implementation with default/FIPS lower-bound policy controls.
- **Important symbols/config:** `KDF_PBKDF2`, constants for min password/salt/iterations/key bits, `lower_bound_checks`, `OSSL_KDF_PARAM_PKCS5`, `pbkdf2_derive`.
- **Dependencies:** HMAC APIs, provider digest loader/utilities, FIPS indicator hooks, generated `pbkdf2.inc`.
- **Integration role:** Standard PBKDF2 KDF in default and FIPS providers.
- **Risks:** Relaxed mode in default can accept weak settings; extremely large iter values can be costly; digest XOF explicitly rejected.
- **Study notes:** Default digest is SHA-1 unless overridden; FIPS self-test temporarily lowers iteration minimum for self-test vectors.

### `sources/security/openssl/providers/implementations/kdfs/pbkdf2.inc.in`
- **Purpose:** PBKDF2 parameter decoder template.
- **Important symbols/config:** Properties, digest, password, salt, iter, pkcs5 flag; gettable size + FIPS approved indicator.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Defines the PBKDF2 provider param ABI.
- **Risks:** `pkcs5` semantics invert into `lower_bound_checks` in code (`pkcs5==0` enables stricter checks).
- **Study notes:** FIPS indicator exposed through get params.

### `sources/security/openssl/providers/implementations/kdfs/pkcs12kdf.c`
- **Purpose:** PKCS#12 password-based KDF (ID-based diversifier for key/IV/MAC material).
- **Important symbols/config:** `KDF_PKCS12`, `pkcs12kdf_derive`, params `id`, `iter`, digest, pass, salt.
- **Dependencies:** EVP digest, provider digest loader, generated `pkcs12kdf.inc`.
- **Integration role:** Legacy-compatible PKCS#12 derivation in provider KDF framework.
- **Risks:** Legacy algorithm/security posture; large pass/salt can inflate temporary buffers; fuzzing mode clamps iteration count.
- **Study notes:** Uses digest block size/output size (`v`/`u`) per PKCS#12 derivation procedure.

### `sources/security/openssl/providers/implementations/kdfs/pkcs12kdf.inc.in`
- **Purpose:** Decoder template for PKCS#12 KDF params.
- **Important symbols/config:** Properties, digest, password, salt, iter, PKCS12 ID.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Generates decode helpers used in `pkcs12kdf.c`.
- **Risks:** `p12id` validation is deferred to algorithm behavior, not strong pre-validation here.
- **Study notes:** `get` exposes unbounded size (`SIZE_MAX`) in implementation.

### `sources/security/openssl/providers/implementations/kdfs/pvkkdf.c`
- **Purpose:** PVK KDF (legacy Microsoft PVK-style) deriving digest(salt || password).
- **Important symbols/config:** `KDF_PVK`, default digest SHA-1, simple derive path with one digest evaluation.
- **Dependencies:** EVP digest APIs, provider digest loader, generated `pvkkdf.inc`.
- **Integration role:** Legacy-provider KDF for PVK import/use cases.
- **Risks:** No stretching/iteration; weak by modern standards; output must be at least digest size.
- **Study notes:** Context cleanup aggressively zeroes memory (`OPENSSL_cleanse`).

### `sources/security/openssl/providers/implementations/kdfs/pvkkdf.inc.in`
- **Purpose:** Decoder template for PVK KDF set/get params.
- **Important symbols/config:** Properties, digest, password, salt; gettable size.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Generated decoder consumed in `pvkkdf.c`.
- **Risks:** Minimal validation means security posture depends on caller choices and digest.
- **Study notes:** No iteration or policy params exposed.

### `sources/security/openssl/providers/implementations/kdfs/scrypt.c`
- **Purpose:** scrypt KDF provider implementation plus internal Salsa20/BlockMix/ROMix logic.
- **Important symbols/config:** `KDF_SCRYPT` defaults (`N=2^20, r=8, p=1, maxmem≈1GiB`), params `N/r/p/maxmem`, fixed digest fetch (`sha256`), `scrypt_alg` overflow/memory checks.
- **Dependencies:** EVP digest fetch, PBKDF2 helper (`ossl_pkcs5_pbkdf2_hmac_ex`), generated `scrypt.inc`.
- **Integration role:** Default-provider memory-hard password KDF.
- **Risks:** Expensive by design; callers can set costly params (bounded by overflow and maxmem checks); incorrect `N` (not power-of-two) rejected.
- **Study notes:** If output buffer is `NULL`, implementation can be used as parameter-validation check path.

### `sources/security/openssl/providers/implementations/kdfs/scrypt.inc.in`
- **Purpose:** Decoder template for scrypt params.
- **Important symbols/config:** Password, salt, `SCRYPT_N`, `SCRYPT_R`, `SCRYPT_P`, `SCRYPT_MAXMEM`, properties.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Typed parsing layer for `kdf_scrypt_set_ctx_params`.
- **Risks:** Type declarations (`r/p` as uint32) must match runtime expectations.
- **Study notes:** `get` exposes generic size only.

### `sources/security/openssl/providers/implementations/kdfs/snmpkdf.c`
- **Purpose:** SNMP USM key localization KDF (RFC 3414 / SP800-135).
- **Important symbols/config:** `KDF_SNMPKDF`, password expansion target `1,048,576` bytes, min password length `8`, digest + engine ID + localized hash flow.
- **Dependencies:** EVP digest/provider loader, generated `snmpkdf.inc`, optional FIPS digest-family restriction.
- **Integration role:** Provider KDF for SNMPv3 key derivation/localization.
- **Risks:** Fixed 1MB hashing per call is intentionally costly; parameter rejection is strict for password lengths; keylen must accommodate digest output.
- **Study notes:** Output can be truncated to requested key length after full digest computation.

### `sources/security/openssl/providers/implementations/kdfs/snmpkdf.inc.in`
- **Purpose:** Decoder template for SNMP KDF.
- **Important symbols/config:** Properties, digest, engine ID, password; gettable size.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Generates `snmpkdf.inc` for runtime decoding.
- **Risks:** Engine ID length policy is not encoded here, so caller-driven.
- **Study notes:** Simple API surface compared to other KDFs.

### `sources/security/openssl/providers/implementations/kdfs/srtpkdf.c`
- **Purpose:** SRTP/SRTCP KDF implementation (RFC 3711 / SP800-135) for deriving cipher/auth/salt keys by label.
- **Important symbols/config:** `KDF_SRTPKDF`, label space `0..7`, KDR power-of-two constraint (`<=2^24`), AES-CTR-only cipher acceptance, index lengths (SRTP 6 bytes / SRTCP 4 bytes).
- **Dependencies:** EVP cipher APIs, BIGNUM for `(index DIV kdr)` handling, provider cipher loader, generated `srtpkdf.inc`.
- **Integration role:** Specialized provider KDF for SRTP key schedule material.
- **Risks:** Many interdependent params (`label`, `kdr`, `index`) can fail late; output-size expectations depend on label/cipher; wrong index length rejected during derive.
- **Study notes:** Uses derived salt as IV for AES-CTR encryption of zero buffer to obtain key material.

### `sources/security/openssl/providers/implementations/kdfs/srtpkdf.inc.in`
- **Purpose:** Decoder template for SRTP KDF params.
- **Important symbols/config:** Properties, cipher, key, salt, index, kdr, label; gettable size.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Defines public parameter interface for `srtpkdf.c`.
- **Risks:** Caller must coordinate param combinations correctly; decoder alone does not enforce all cross-field constraints.
- **Study notes:** `kdr` typed as uint32 to match algorithm implementation.

### `sources/security/openssl/providers/implementations/kdfs/sshkdf.c`
- **Purpose:** SSH transport KDF (RFC 4253 §7.2) generating key material from `K`, exchange hash `H`, type byte, and session ID.
- **Important symbols/config:** `KDF_SSHKDF`, type must be one char in `'A'..'F'`, digest set via provider loader with XOF rejection, FIPS digest/key indicator checks.
- **Dependencies:** EVP digest APIs, provider utilities, generated `sshkdf.inc`, FIPS indicator framework.
- **Integration role:** Provider KDF used by SSH stack-compatible consumers.
- **Risks:** `type` parsing is strict (`data_size == 1`), easy caller mismatch; missing any of key/hash/session/type fails derive.
- **Study notes:** In FIPS build, explicit self-test call is intentionally omitted (comment cites IG guidance).

### `sources/security/openssl/providers/implementations/kdfs/sshkdf.inc.in`
- **Purpose:** Decoder template for SSHKDF params.
- **Important symbols/config:** Properties, digest, key, exchange hash, session ID, type, FIPS digest/key-check params; gettable size + FIPS approved indicator.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Generated decode glue for `sshkdf.c`.
- **Risks:** Type field is UTF-8 string in decoder but consumed as single-byte semantic in implementation.
- **Study notes:** Good reference for expected parameter names when wiring higher-level EVP_KDF callers.

