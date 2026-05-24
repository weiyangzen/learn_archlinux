# Research: sources/security/openssl/providers/implementations/macs/poly1305_prov.inc.in

Source group: `group-027054-e238b1213e73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/providers/implementations/macs/blake2_mac_impl.c`
- **Purpose:** Shared provider-side MAC implementation template for BLAKE2 MACs; parameterized by macros so one body serves both BLAKE2b and BLAKE2s.
- **Important symbols/config:** `blake2_mac_data_st` (holds `BLAKE2_CTX`, `BLAKE2_PARAM`, fixed key buffer), `blake2_setkey`, `blake2_mac_init/update/final`, ctx param getters/setters, `BLAKE2_FUNCTIONS` dispatch table.
- **Dependencies:** OpenSSL provider core dispatch/params APIs, `prov/blake2.h`, `prov/blake2_params.inc` decoders/lists, provider liveness check `ossl_prov_is_running()`.
- **Integration role:** Implements the `OSSL_FUNC_MAC_*` contract; concrete algorithm files define macros (`BLAKE2_*`) and include this file to emit variant-specific symbols.
- **Risks:** `blake2_mac_final()` sets `*outl` but does not validate `outsize`; correctness relies on caller/provider framework sizing discipline. Key is zeroed on free, but not cleared on every re-key (overwritten/padded).
- **Study notes:** `cust`/`salt` are set by directly reading `OSSL_PARAM` internals because helper API lacks needed pointer-style access.

### `sources/security/openssl/providers/implementations/macs/blake2b_mac.c`
- **Purpose:** Instantiates BLAKE2b MAC by macro-binding constants/functions then including `blake2_mac_impl.c`.
- **Important symbols/config:** Maps `BLAKE2_CTX`→`BLAKE2B_CTX`, `BLAKE2_INIT_KEY`→`ossl_blake2b_init_key`, dispatch symbol `ossl_blake2bmac_functions`.
- **Dependencies:** Compile-time dependency on shared impl include.
- **Integration role:** Produces the concrete provider dispatch table for BLAKE2b MAC.
- **Risks:** Include-based template pattern can hide coupling; macro mismatch would silently alter behavior at compile time.
- **Study notes:** No runtime logic here; all behavior inherited from shared impl.

### `sources/security/openssl/providers/implementations/macs/blake2s_mac.c`
- **Purpose:** Instantiates BLAKE2s MAC variant using same include-template model.
- **Important symbols/config:** `BLAKE2_CTX`→`BLAKE2S_CTX`, `BLAKE2_*` setters/update/final bound to `ossl_blake2s_*`, dispatch `ossl_blake2smac_functions`.
- **Dependencies:** `blake2_mac_impl.c`.
- **Integration role:** Variant-specific entrypoint exported to provider algorithm tables.
- **Risks:** Same macro-template coupling risks as BLAKE2b file.
- **Study notes:** Behavior parity with BLAKE2b is intentional except size/constant differences.

### `sources/security/openssl/providers/implementations/macs/build.info`
- **Purpose:** Build manifest mapping MAC implementation sources to provider libraries (`libdefault.a`, `libfips.a`) via goal variables.
- **Important symbols/config:** `$BLAKE2_GOAL` only targets default provider; GMAC/HMAC/KMAC/CMAC target default+FIPS; conditional inclusion blocks gated by `disabled{...}`.
- **Dependencies:** OpenSSL unified build system and feature-disable configuration.
- **Integration role:** Controls which MACs compile into which provider module.
- **Risks:** Misconfigured goal membership changes provider availability/compliance surface (e.g., BLAKE2 absent in FIPS by design).
- **Study notes:** Manifest encodes policy separation (FIPS-approved vs non-approved algorithms) at build time.

### `sources/security/openssl/providers/implementations/macs/cmac_prov.c`
- **Purpose:** Provider MAC implementation for CMAC on top of legacy/internal CMAC APIs.
- **Important symbols/config:** `cmac_data_st` (`CMAC_CTX`, `PROV_CIPHER`, FIPS indicator state), `cmac_set_ctx_params` enforces CBC mode, optional FIPS-only cipher allowlist and TDES indicator path, dispatch `ossl_cmac_functions`.
- **Dependencies:** `openssl/cmac.h`, provider cipher loader utilities, generated param decoder include `cmac_prov.inc`, FIPS indicator/securitycheck helpers.
- **Integration role:** Exposes CMAC through provider MAC interface with dynamic cipher selection via params.
- **Risks:** Correctness depends on setting cipher/key before init; runtime rejects wrong mode. In FIPS, TDES path is complex and policy-dependent (`FIPS_CONFIG_TDES_ENCRYPT_DISABLED`).
- **Study notes:** `cmac_setkey()` consumes and then resets `PROV_CIPHER` wrapper, so parameter ordering matters for reconfiguration flows.

### `sources/security/openssl/providers/implementations/macs/cmac_prov.inc.in`
- **Purpose:** Template generating typed OSSL_PARAM decoders for CMAC get/set params.
- **Important symbols/config:** Getter fields: size, block size, FIPS approved indicator; setter fields: cipher, properties, key, `OSSL_CIPHER_PARAM_FIPS_ENCRYPT_CHECK`.
- **Dependencies:** Perl-side `OpenSSL::paramnames::produce_param_decoder`.
- **Integration role:** Produces `cmac_prov.inc` consumed by `cmac_prov.c` for safer parameter parsing.
- **Risks:** Decoder schema drift vs C usage can break runtime param handling.
- **Study notes:** `fips`-tagged fields signal conditional emission/use in FIPS builds.

### `sources/security/openssl/providers/implementations/macs/gmac_prov.c`
- **Purpose:** GMAC provider MAC implementation using `EVP_CIPHER_CTX` in GCM mode.
- **Important symbols/config:** `gmac_data_st` (`EVP_CIPHER_CTX`, `PROV_CIPHER`), fixed output size `EVP_GCM_TLS_TAG_LEN`, `gmac_set_ctx_params` supports cipher/key/IV.
- **Dependencies:** EVP cipher APIs, provider cipher loader, generated `gmac_prov.inc`.
- **Integration role:** Implements GMAC as authenticated-data-only use of GCM cipher backend.
- **Risks:** Requires valid GCM cipher and key length matching cipher; param order matters (cipher must be loaded before key validation). `final` retrieves tag via `OSSL_CIPHER_PARAM_AEAD_TAG`.
- **Study notes:** Update loop chunks at `INT_MAX` to avoid integer truncation in `EVP_EncryptUpdate`.

### `sources/security/openssl/providers/implementations/macs/gmac_prov.inc.in`
- **Purpose:** Param decoder template for GMAC.
- **Important symbols/config:** get: `OSSL_MAC_PARAM_SIZE`; set: cipher, properties, key, IV.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Generated include standardizes parameter extraction for `gmac_prov.c`.
- **Risks:** Missing/invalid IV type rejected at runtime; decoder defines accepted shape.
- **Study notes:** No FIPS indicator fields here unlike CMAC/HMAC/KMAC.

### `sources/security/openssl/providers/implementations/macs/hmac_prov.c`
- **Purpose:** Provider HMAC implementation with optional TLS record-specialized path and FIPS indicator support.
- **Important symbols/config:** `hmac_data_st` holds `HMAC_CTX`, selected digest, copied key buffer, TLS fields (`tls_data_size`, header buffering, `tls_mac_out`), internal/FIPS flags; dispatch tables for normal and `internal` variants (FIPS build).
- **Dependencies:** `openssl/hmac.h`, provider digest loader, `ssl3_cbc_digest_record` for constant-time TLS MAC computation, generated `hmac_prov.inc`.
- **Integration role:** General HMAC service for provider; also supplies internal-only entrypoint to bypass direct key-size indicator checks when embedded by other approved primitives.
- **Risks:** TLS mode is stateful and strict about first update containing exactly 13-byte TLS header; misuse causes failure. Key material persists in heap copy until freed (intended for TLS path).
- **Study notes:** `hmac_setkey()` keeps key copy intentionally; reinit path avoids illegal all-zero arg combination in `HMAC_Init_ex`.

### `sources/security/openssl/providers/implementations/macs/hmac_prov.inc.in`
- **Purpose:** Decoder template for HMAC params.
- **Important symbols/config:** get: size, block size, FIPS approved indicator; set: digest/properties/key/TLS data size/FIPS key-check control.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Generated C structs/decoders used by HMAC get/set handlers.
- **Risks:** TLS mode activation hinges on `OSSL_MAC_PARAM_TLS_DATA_SIZE`; wrong setting changes update/final semantics.
- **Study notes:** FIPS control params are explicitly first-class in schema.

### `sources/security/openssl/providers/implementations/macs/kmac_prov.c`
- **Purpose:** Provider implementation of KMAC128/KMAC256 (including XOF behavior) per SP800-185 using Keccak-based digest backend.
- **Important symbols/config:** bounds (`KMAC_MAX_OUTPUT_LEN`, `KMAC_MAX_CUSTOM`, key min/max), encoded constants (`kmac_string`), `kmac_data_st` (encoded key/custom buffers, out length, xof flag), `kmac_bytepad_encode_key`, macro-generated dispatch tables for normal/internal variants.
- **Dependencies:** EVP digest APIs, provider digest loader, SP800-185 helpers (`ossl_sp800_185_*`), generated `kmac_prov.inc`, FIPS indicator helpers.
- **Integration role:** Bridges provider MAC API to KMAC construction logic while reusing EVP digest context for Keccak operations.
- **Risks:** Strong dependence on pre-init parameter ordering (documented); invalid lengths/custom/key rejected. Output length and FIPS short-MAC policy interplay can fail in strict mode.
- **Study notes:** `kmac_init` materializes `bytepad(encode_string("KMAC") || encode_string(S), w)` dynamically; key/custom stored pre-encoded for efficient absorb sequence.

### `sources/security/openssl/providers/implementations/macs/kmac_prov.inc.in`
- **Purpose:** Param decoder template for KMAC constructor/get/set.
- **Important symbols/config:** new: digest/properties; get: size/block size/FIPS indicator; set: xof/size/key/custom/FIPS key-check/no-short-mac controls.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Defines accepted OSSL_PARAM schema for KMAC contexts.
- **Risks:** Schema determines behavior toggles (`xof`, output size policy); incorrect client params can silently keep defaults.
- **Study notes:** Presence of both `ind_k` and `ind_sht` mirrors dual FIPS policy checks in code.

### `sources/security/openssl/providers/implementations/macs/poly1305_prov.c`
- **Purpose:** Provider MAC implementation for Poly1305 using low-level `crypto/poly1305.h`.
- **Important symbols/config:** `poly1305_data_st` (`POLY1305` state + `updated` flag), strict key length `POLY1305_KEY_SIZE`, constant output `POLY1305_DIGEST_SIZE`.
- **Dependencies:** low-level Poly1305 routines, generated `poly1305_prov.inc`, provider liveness checks.
- **Integration role:** Lightweight fixed-parameter MAC backend in default provider.
- **Risks:** Reinit without key is intentionally limited (`updated == 0` only); callers expecting generic reinit semantics may fail. `final` does not check `outsize`.
- **Study notes:** No FIPS indicator plumbing in this file; simpler than HMAC/KMAC/CMAC paths.

### `sources/security/openssl/providers/implementations/macs/poly1305_prov.inc.in`
- **Purpose:** Decoder template for Poly1305 params.
- **Important symbols/config:** get `size`; set `key`.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Generated include provides parser structs/functions for `poly1305_prov.c`.
- **Risks:** Minimal parameter surface means little runtime configurability beyond keying.
- **Study notes:** Consistent with Poly1305’s fixed tag length and algorithm shape.

### `sources/security/openssl/providers/implementations/macs/siphash_prov.c`
- **Purpose:** Provider implementation of SipHash MAC with configurable output size and round counts.
- **Important symbols/config:** `siphash_data_st` with live state + `sipcopy` for key-based reinit, optional `crounds/drounds` overrides, params handlers for size/rounds/key.
- **Dependencies:** `crypto/siphash.h`, generated `siphash_prov.inc`, provider dispatch/param APIs.
- **Integration role:** Exposes SipHash as provider MAC with tunable security/performance parameters.
- **Risks:** Invalid key length (`SIPHASH_KEY_SIZE` required) fails silently via return 0 (no explicit `ERR_raise` here unlike many others). Round customization can weaken/alter expected security profile if misused.
- **Study notes:** `init` without key restores `sipcopy` snapshot, enabling deterministic reset to keyed initial state after one explicit key setup.

### `sources/security/openssl/providers/implementations/macs/siphash_prov.inc.in`
- **Purpose:** Decoder template for SipHash get/set params.
- **Important symbols/config:** get: size, c-rounds, d-rounds; set: size, key, c-rounds, d-rounds.
- **Dependencies:** `produce_param_decoder`.
- **Integration role:** Generated parsing layer used by SipHash provider implementation.
- **Risks:** Accepting round-count params at runtime places burden on callers to choose safe values.
- **Study notes:** Parameter model directly mirrors `siphash_set_params()` mutable fields.

