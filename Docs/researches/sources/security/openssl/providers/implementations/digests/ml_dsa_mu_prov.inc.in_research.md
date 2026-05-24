# Research: sources/security/openssl/providers/implementations/digests/ml_dsa_mu_prov.inc.in

Source group: `group-027045-4a4532f6324a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/providers/implementations/digests/blake2_impl.h`
- **Purpose:** Low-level BLAKE2 utility primitives: endian-safe loads/stores and bit rotations.
- **Important symbols/config:** `load32/64`, `store32/64`, `load48/store48` (BLAKE2s node offset handling), `rotr32/64`; endian branch via `DECLARE_IS_ENDIAN` / `IS_LITTLE_ENDIAN`.
- **Dependencies:** `<openssl/e_os2.h>`, `internal/endian.h`, `memcpy`.
- **Integration role:** Shared by `blake2b_prov.c` and `blake2s_prov.c` to keep algorithm code portable and aliasing-safe.
- **Risks/study notes:** Rotation helpers assume valid shift counts; correctness is tightly coupled to BLAKE2 constant rotations. Endian handling avoids UB from unaligned loads.

### `sources/security/openssl/providers/implementations/digests/blake2_prov.c`
- **Purpose:** Provider dispatch glue for BLAKE2s-256 and BLAKE2b-512.
- **Important symbols/config:** `IMPLEMENT_BLAKE_functions(...)` macro generates `newctx/init/update/final/dup/copy/get/set params`; supports runtime digest-size override via `OSSL_DIGEST_PARAM_SIZE`.
- **Dependencies:** `prov/blake2.h`, `prov/digestcommon.h`, generated `blake2_prov.inc`.
- **Integration role:** Bridges core BLAKE2 compression implementations to OpenSSL provider `OSSL_DISPATCH` interface.
- **Risks/study notes:** `set_ctx_params` enforces `1..OUTBYTES`; final checks output buffer size. Macro-heavy flow can hide control paths during review.

### `sources/security/openssl/providers/implementations/digests/blake2_prov.inc.in`
- **Purpose:** Template for generated parameter decoders used by BLAKE2 provider glue.
- **Important symbols/config:** `produce_param_decoder` for `blake_get_ctx_params` and `blake_set_ctx_params` (`OSSL_DIGEST_PARAM_SIZE`).
- **Dependencies:** OpenSSL build-time Perl generator (`OpenSSL::paramnames`).
- **Integration role:** Produces `blake2_prov.inc` consumed by `blake2_prov.c`.
- **Risks/study notes:** Decoder schema drift can silently break param negotiation if names/types change.

### `sources/security/openssl/providers/implementations/digests/blake2b_prov.c`
- **Purpose:** Full BLAKE2b algorithm implementation for provider.
- **Important symbols/config:** `blake2b_IV`, `blake2b_sigma`, `blake2b_compress`, param setters (`*_param_set_*`), keyed init, final cleanse.
- **Dependencies:** `blake2_impl.h`, `prov/blake2.h`, `OPENSSL_cleanse`, `assert`.
- **Integration role:** Supplies `ossl_blake2b_init/update/final` etc. called by provider wrapper (`blake2_prov.c`).
- **Risks/study notes:** Assumes packed `BLAKE2B_PARAM` size 64; `OPENSSL_SMALL_FOOTPRINT` changes perf/size tradeoff; buffer stashing logic is subtle but required for final-block semantics.

### `sources/security/openssl/providers/implementations/digests/blake2s_prov.c`
- **Purpose:** Full BLAKE2s algorithm implementation (32-bit variant).
- **Important symbols/config:** `blake2s_IV`, `blake2s_sigma`, `blake2s_compress`, `store48/load*` usage in param handling.
- **Dependencies:** `blake2_impl.h`, `prov/blake2.h`, `OPENSSL_cleanse`.
- **Integration role:** Backend implementation for provider-dispatched BLAKE2s operations.
- **Risks/study notes:** Same final-block buffering pattern as BLAKE2b; `BLAKE2S_PARAM` packed-size assumption (`assert(sizeof)==32`) is critical.

### `sources/security/openssl/providers/implementations/digests/build.info`
- **Purpose:** Build wiring for digest implementations across provider libs.
- **Important symbols/config:** Goal variables (`$SHA2_GOAL`, `$BLAKE2_GOAL`, etc.), conditional `IF[{- !$disabled{...} -}]` inclusion, provider routing (default/fips/legacy).
- **Dependencies:** OpenSSL unified build system.
- **Integration role:** Decides which digest source files compile into which provider archives.
- **Risks/study notes:** Misrouting affects algorithm availability/compliance (e.g., legacy vs default vs fips). `module` conditional affects RIPEMD placement.

### `sources/security/openssl/providers/implementations/digests/cshake_prov.c`
- **Purpose:** cSHAKE provider implementation with SP800-185 function-name/customization support.
- **Important symbols/config:** `CSHAKE_CTX`, `CSHAKE_MAX_STRING=512`, encoded known function names (`KMAC`, `TupleHash`, `ParallelHash`), deferred `check_init()`, selectable SHAKE vs `CSHAKE-KECCAK-*`.
- **Dependencies:** EVP fetch/init/update/squeeze APIs, `internal/sha3.h`, generated `cshake_prov.inc`.
- **Integration role:** Exposes `ossl_cshake_128_functions` / `ossl_cshake_256_functions` dispatch tables.
- **Risks/study notes:** Strict function-name whitelist; encoded string size caps; behavior differs from SHAKE by setting safe default `xoflen` (32/64) at init.

### `sources/security/openssl/providers/implementations/digests/cshake_prov.inc.in`
- **Purpose:** Template for cSHAKE set/get ctx-param decoders.
- **Important symbols/config:** decodes `XOFLEN/SIZE`, `FUNCTION_NAME`, `CUSTOMIZATION`, `PROPERTIES`.
- **Dependencies:** `OpenSSL::paramnames`.
- **Integration role:** Generates `cshake_prov.inc` used by `cshake_prov.c`.
- **Risks/study notes:** Type mismatches (e.g., non-UTF8 for function/custom) are rejected in runtime set-paths.

### `sources/security/openssl/providers/implementations/digests/digestcommon.c`
- **Purpose:** Shared helper to answer generic digest metadata queries.
- **Important symbols/config:** `ossl_digest_default_get_params` sets block size, digest size, XOF flag, ALGID_ABSENT flag.
- **Dependencies:** generated `digestcommon.inc`, OSSL_PARAM setters, provider error reporting.
- **Integration role:** Common utility used by many digest provider files.
- **Risks/study notes:** If decoder schema or flag mapping changes, many providers regress simultaneously.

### `sources/security/openssl/providers/implementations/digests/digestcommon.inc.in`
- **Purpose:** Template for shared digest metadata param decoder.
- **Important symbols/config:** decodes `BLOCK_SIZE`, `SIZE`, `XOF`, `ALGID_ABSENT`.
- **Dependencies:** build-time paramname generator.
- **Integration role:** Generates `digestcommon.inc`.
- **Risks/study notes:** Small file but central impact due to shared use.

### `sources/security/openssl/providers/implementations/digests/md2_prov.c`
- **Purpose:** Provider wrapper for MD2.
- **Important symbols/config:** `IMPLEMENT_digest_functions(md2, ...)`.
- **Dependencies:** deprecated low-level MD2 APIs.
- **Integration role:** Registers MD2 digest methods (typically legacy provider via build rules).
- **Risks/study notes:** MD2 is obsolete; security use should be avoided.

### `sources/security/openssl/providers/implementations/digests/md4_prov.c`
- **Purpose:** Provider wrapper for MD4.
- **Important symbols/config:** macro-generated dispatch via `IMPLEMENT_digest_functions(md4, ...)`.
- **Dependencies:** deprecated MD4 APIs.
- **Integration role:** Exposes MD4 digest in configured provider.
- **Risks/study notes:** Cryptographically broken; legacy compatibility only.

### `sources/security/openssl/providers/implementations/digests/md5_prov.c`
- **Purpose:** Provider wrapper for MD5.
- **Important symbols/config:** `IMPLEMENT_digest_functions(md5, ...)`.
- **Dependencies:** deprecated MD5 low-level API.
- **Integration role:** MD5 digest dispatch for provider.
- **Risks/study notes:** Collision-broken; acceptable only for non-security legacy uses.

### `sources/security/openssl/providers/implementations/digests/md5_sha1_prov.c`
- **Purpose:** Composite MD5+SHA1 digest (mainly TLS/SSL legacy compatibility).
- **Important symbols/config:** custom `set_ctx_params` supports `OSSL_DIGEST_PARAM_SSL3_MS` -> `EVP_CTRL_SSL3_MASTER_SECRET`.
- **Dependencies:** `prov/md5_sha1.h`, provider macro with settable ctx support.
- **Integration role:** Special-case digest needed by old protocol flows.
- **Risks/study notes:** Legacy-protocol coupling; parameter misuse could affect handshake compatibility/security posture.

### `sources/security/openssl/providers/implementations/digests/mdc2_prov.c`
- **Purpose:** Provider wrapper for MDC2 with custom ctx parameter handling.
- **Important symbols/config:** `mdc2_set_ctx_params` decodes `OSSL_DIGEST_PARAM_PAD_TYPE` into `ctx->pad_type`.
- **Dependencies:** deprecated MDC2 API, generated `mdc2_prov.inc`.
- **Integration role:** Exposes MDC2 plus pad-type tuning hook.
- **Risks/study notes:** Legacy algorithm; malformed/unsupported pad values rely on downstream behavior.

### `sources/security/openssl/providers/implementations/digests/mdc2_prov.inc.in`
- **Purpose:** Template for MDC2 ctx-param decoder generation.
- **Important symbols/config:** decodes only `PAD_TYPE` (`uint`).
- **Dependencies:** `OpenSSL::paramnames`.
- **Integration role:** Generates `mdc2_prov.inc` for runtime param parsing.
- **Risks/study notes:** Minimal surface, but decoder correctness gates pad configurability.

### `sources/security/openssl/providers/implementations/digests/ml_dsa_mu_prov.c`
- **Purpose:** Specialized digest-like provider implementing ML-DSA `mu = SHAKE256(tr || M', 64)` preprocessing.
- **Important symbols/config:** `MU_CTX`, fixed output `SHAKE256_SIZE=64`, context string cap 255, public key hashing + optional prehash OID flow, strict input-length tracking (`remaining`) for HASH-ML-DSA.
- **Dependencies:** `crypto/ml_dsa.h`, `prov/der_pq_dsa.h`, internal ML-DSA helpers (`ossl_ml_dsa_mu_*`), generated `ml_dsa_mu_prov.inc`.
- **Integration role:** Digest provider primitive for PQ signature pipeline, not a general-purpose hash.
- **Risks/study notes:** Requires pubkey param before use (`PROV_R_MISSING_KEY`); digestname mapping must succeed; final fails if expected prehash bytes not fully supplied.

### `sources/security/openssl/providers/implementations/digests/ml_dsa_mu_prov.inc.in`
- **Purpose:** Template for ML-DSA mu get/set param decoders.
- **Important symbols/config:** get: `SIZE`, `XOFLEN`; set: context string, properties, pubkey, digest name.
- **Dependencies:** build-time decoder generator.
- **Integration role:** Generates `ml_dsa_mu_prov.inc` for provider runtime param decoding.
- **Risks/study notes:** Declared `SIZE` as `uint` in template while runtime sets `size_t`; worth watching for type-alignment assumptions.

### `sources/security/openssl/providers/implementations/digests/null_prov.c`
- **Purpose:** Null digest implementation (zero-size digest).
- **Important symbols/config:** no-op init/update/final; overrides `PROV_FUNC_DIGEST_FINAL` macro to avoid warnings for `dgstsize == 0`.
- **Dependencies:** provider digest macro framework.
- **Integration role:** Utility/placeholder digest algorithm for contexts that need a “no digest” primitive.
- **Risks/study notes:** Security-neutral by design; easy to misuse if selected unintentionally.

### `sources/security/openssl/providers/implementations/digests/ripemd_prov.c`
- **Purpose:** Provider wrapper for RIPEMD160.
- **Important symbols/config:** macro-generated dispatch.
- **Dependencies:** deprecated RIPEMD low-level API.
- **Integration role:** Optional RIPEMD160 availability (default and/or legacy depending on build mode).
- **Risks/study notes:** Not collision-resistant by modern standards for new security designs.

### `sources/security/openssl/providers/implementations/digests/sha2_prov.c`
- **Purpose:** SHA-1/SHA-2 provider implementations plus state serialization/deserialization.
- **Important symbols/config:** `SHA2_FLAGS`, SHA1 SSL3 master secret param path, `SHA256_Serialize/Deserialize`, `SHA512_Serialize/Deserialize`, macro-generated variants including truncated/internal forms.
- **Dependencies:** low-level SHA APIs, `openssl/byteorder.h`, generated `sha2_prov.inc`.
- **Integration role:** Core digest providers widely used across EVP and protocol layers.
- **Risks/study notes:** Deserializers explicitly trust input (only basic checks); must not ingest untrusted serialized state. SHA-1 kept for compatibility, not modern signature security.

### `sources/security/openssl/providers/implementations/digests/sha2_prov.inc.in`
- **Purpose:** Template for SHA1-specific ctx-param decoder.
- **Important symbols/config:** decodes `OSSL_DIGEST_PARAM_SSL3_MS`.
- **Dependencies:** param decoder generator.
- **Integration role:** Supplies `sha1_set_ctx_params_decoder` used in `sha2_prov.c`.
- **Risks/study notes:** Narrow compatibility hook tied to legacy SSL3/TLS behavior.

### `sources/security/openssl/providers/implementations/digests/sha3_prov.c`
- **Purpose:** Main Keccak-family provider backend: SHA3, KECCAK, SHAKE, cSHAKE-KECCAK; includes serialization and HW-accelerated paths.
- **Important symbols/config:** padding constants, `KECCAK1600_CTX` lifecycle, `shake_*_ctx_params` for XOF length, serialization with impl IDs/magic strings, architecture-specific method selection (`s390x`, ARMv8.2 SHA3).
- **Dependencies:** `internal/sha3.h`, provider macros, CPUID/arch hooks, generated `sha3_prov.inc`.
- **Integration role:** Exposes large dispatch surface (`ossl_sha3_*`, `ossl_shake_*`, `ossl_keccak_*`, `ossl_cshake_keccak_*`).
- **Risks/study notes:** Serialization/deserialization marked for trusted input only; hardware-path divergence increases testing matrix; XOF length unset for SHAKE defaults to invalid sentinel until configured.

### `sources/security/openssl/providers/implementations/digests/sha3_prov.inc.in`
- **Purpose:** Template for SHAKE get/set ctx-param decoders.
- **Important symbols/config:** `XOFLEN` and alias `SIZE` decoding.
- **Dependencies:** `OpenSSL::paramnames`.
- **Integration role:** Generates `sha3_prov.inc` used by SHA3/SHAKE provider code.
- **Risks/study notes:** Alias handling consistency (`SIZE` ↔ `XOFLEN`) is compatibility-critical.

### `sources/security/openssl/providers/implementations/digests/sm3_prov.c`
- **Purpose:** Provider wrapper for SM3.
- **Important symbols/config:** `IMPLEMENT_digest_functions(sm3, ...)`.
- **Dependencies:** `internal/sm3.h`.
- **Integration role:** Registers SM3 digest in default provider when enabled.
- **Risks/study notes:** Straight wrapper; primary risk is build/config omission rather than logic complexity.

### `sources/security/openssl/providers/implementations/digests/wp_prov.c`
- **Purpose:** Provider wrapper for Whirlpool.
- **Important symbols/config:** macro-generated dispatch using deprecated Whirlpool low-level API.
- **Dependencies:** `<openssl/whrlpool.h>`.
- **Integration role:** Legacy digest availability.
- **Risks/study notes:** Whirlpool is legacy in modern ecosystems; keep for compatibility, not new protocol design.

