# Research: sources/security/openssl/providers/fips-sources.checksums

Source group: `group-027032-b427dbdeeea3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/providers/baseprov.c`
- **Purpose:** Entry point and dispatch table for the built-in **Base provider**; exposes a narrow set of operations (encoder/decoder/store/rand) plus provider metadata.
- **Important symbols/config:** `ossl_base_provider_init`, `base_dispatch_table`, `base_query`, `base_encoder`/`base_decoder` (from `encoders.inc`/`decoders.inc` with `provider=base`), `base_store` (from `stores.inc`), `base_rands` (`SEED-SRC`, optional `JITTER` via `OPENSSL_NO_JITTER`).
- **Dependencies:** Core dispatch upcalls (`OSSL_FUNC_CORE_GET_*`), provider context helpers (`ossl_prov_ctx_*`), BIO bridge (`ossl_prov_bio_from_dispatch`, `ossl_bio_prov_init_bio_method`), common running-state helper `ossl_prov_is_running()`.
- **Integration role:** Built into `libcrypto`; wires core `OSSL_LIB_CTX` into provider context so provider-side ops use caller’s context.
- **Risks:** Static function-pointer globals (`c_gettable_params`, `c_get_params`) assume stable single-core wiring; if misused across unusual multi-libcrypto setups, behavior could be fragile.
- **Study notes:** Compare with `defltprov.c` to understand shared provider-init pattern and minimal-vs-full algorithm exposure.

### FILE: `sources/security/openssl/providers/build.info`
- **Purpose:** Build graph and linkage policy for provider-side libraries/modules (`libcommon.a`, `libfips.a`, `liblegacy.a`, `libdefault.a`) and built-in providers.
- **Important symbols/config:** `DEFINE[$LIBFIPS]=FIPS_MODULE`; legacy built-in toggle via `$disabled{module}` + `STATIC_LEGACY`; conditional `IF[{- !$disabled{fips} -}]` and `IF[{- !$disabled{legacy} -}]`.
- **Dependencies:** Strong deps force implementation libs to pull `libcommon`; FIPS module generation hooks (`fips.ld`, `fipsmodule.cnf`, Windows resource rules).
- **Integration role:** Ensures default/base/null are embedded into `libcrypto`; determines whether legacy is embedded or separate module; governs provider source inclusion order.
- **Risks:** Misplacing sources across these libs can break macro-guard expectations (`FIPS_MODULE`, `STATIC_LEGACY`) and cause policy/compliance regressions.
- **Study notes:** This file is the authoritative map for “which provider code ends up where”; read before tracing runtime behavior.

### FILE: `sources/security/openssl/providers/decoders.inc`
- **Purpose:** Macro-driven registry entries for provider decoder algorithms across classic, modern, and PQ key types.
- **Important symbols/config:** `DECODER` / `DECODER_w_structure`; structure constants (`PrivateKeyInfo`, `SubjectPublicKeyInfo`, `EncryptedPrivateKeyInfo`, `type-specific`, etc.); compile-time feature gates (`OPENSSL_NO_*`).
- **Dependencies:** Expects symbol families like `ossl_<input>_to_<output>_decoder_functions` and structure-specific variants to exist in implementations.
- **Integration role:** Included by provider C files (`defltprov.c`, `baseprov.c`) with `DECODER_PROVIDER` set, generating provider-tagged property strings.
- **Risks:** Registry drift risk if function-symbol naming and macro expansion fall out of sync; heavy conditional compilation can hide missing coverage until specific build configs.
- **Study notes:** Key to understanding OpenSSL’s format-routing pipeline (PEM→DER→type-specific decode delegation).

### FILE: `sources/security/openssl/providers/defltprov.c`
- **Purpose:** Main registry/entrypoint for the **Default provider**; exports broad cryptographic operation coverage.
- **Important symbols/config:** `ossl_default_provider_init`, `deflt_query`, large `deflt_*` algorithm tables (`digests`, `ciphers`, `kdfs`, `keymgmt`, `signature`, `kem`, `encoder/decoder/store`, etc.), `exported_ciphers` cache via `ossl_prov_cache_exported_algorithms`.
- **Dependencies:** Core/provider dispatch plumbing, BIO + seeding dispatch import (`ossl_prov_seeding_from_dispatch`), implementation symbol table in `prov/implementations.h`, algorithm-name constants in `prov/names.h`.
- **Integration role:** Central provider for mainstream EVP fetches; property string `provider=default` controls selection/fetch semantics.
- **Risks:** Very large static registries increase maintenance risk (alias consistency, feature-gate correctness, FIPS/no-FIPS property mismatches).
- **Study notes:** Treat as a provider-side manifest of runtime capabilities; cross-check with `names.h` and implementation files for fetch/debug issues.

### FILE: `sources/security/openssl/providers/encoders.inc`
- **Purpose:** Macro-generated encoder registry covering text, DER/PEM, legacy blobs, structure-specific outputs, and many key families (including PQ).
- **Important symbols/config:** `ENCODER_TEXT`, `ENCODER`, `ENCODER_w_structure`; structure aliases (`PKCS1`, `PKCS3`, `X9.42`, `X9.62`, `type-specific*`); `ENCODER_PROVIDER` tag injection.
- **Dependencies:** Requires matching symbols like `ossl_<sym>_to_<structure>_<output>_encoder_functions`.
- **Integration role:** Included into base/default provider tables; enables `OSSL_ENCODER_CTX_new_for_pkey()` compatibility with legacy i2d/PEM APIs and direct encoder fetches.
- **Risks:** Duplication-heavy tables are error-prone (missing one format/structure variant for a new key type).
- **Study notes:** Good reference for mapping old serialization APIs to provider encoder selections.

### FILE: `sources/security/openssl/providers/fips-sources.checksums`
- **Purpose:** Integrity manifest: SHA-256 digest per source/header/script that composes the FIPS module source set.
- **Important symbols/config:** One line per file: `<sha256>  <path>`, spanning crypto core, provider common, implementations, and headers.
- **Dependencies:** Tied to FIPS build/validation tooling that verifies source identity.
- **Integration role:** Anchor for reproducibility/compliance checks; changes in listed files must be reflected here.
- **Risks:** Any stale checksum invalidates integrity verification; list breadth makes manual maintenance difficult.
- **Study notes:** Pair with `fips.module.sources` to distinguish “membership list” vs “membership + hash”.

### FILE: `sources/security/openssl/providers/fips.checksum`
- **Purpose:** Top-level checksum pointer for `providers/fips-sources.checksums`.
- **Important symbols/config:** Single SHA-256 line over the checksum manifest file itself.
- **Dependencies:** Verification pipeline likely chains from this file to the detailed source checksum list.
- **Integration role:** Tamper-evident wrapper for the lower-level manifest.
- **Risks:** If this is not regenerated when `fips-sources.checksums` changes, FIPS integrity checks should fail.
- **Study notes:** Think of it as “hash of hashes” entrypoint.

### FILE: `sources/security/openssl/providers/fips.module.sources`
- **Purpose:** Canonical plain-text list of files included in FIPS module source scope (without hashes).
- **Important symbols/config:** Exhaustive path list covering crypto/, include/, providers/common/, providers/fips/, providers/implementations/, and selected ssl record files.
- **Dependencies:** Used by generation/validation scripts that assemble and audit FIPS source boundaries.
- **Integration role:** Defines compliance boundary; serves as input for generating/maintaining checksum manifests.
- **Risks:** Boundary drift (missing or extra file) can silently break certification assumptions if not cross-validated.
- **Study notes:** Compare against `fips-sources.checksums` to detect membership mismatch vs digest mismatch.

### FILE: `sources/security/openssl/providers/legacyprov.c`
- **Purpose:** Entry point and algorithm registry for the **Legacy provider** (deprecated/older digests, ciphers, and KDFs).
- **Important symbols/config:** `OSSL_provider_init` (or `ossl_legacy_provider_init` under `STATIC_LEGACY`), `legacy_query`, tables `legacy_digests`/`legacy_ciphers`/`legacy_kdfs`/`legacy_skeymgmt`, provider-side ERR upcall wrappers when module-based.
- **Dependencies:** Uses child libctx (`OSSL_LIB_CTX_new_child`) and provider context helpers; when dynamic, caches core error upcalls.
- **Integration role:** Enables explicit legacy algorithm fetches (`provider=legacy`), separate from default provider policy.
- **Risks:** In `OSSL_FUNC_CORE_COUNT_TO_MARK` case, code uses `OSSL_FUNC_core_count_to_mark(in)` instead of `tmp`; this looks suspicious and could be a bug/typo path. Also sensitive to multi-libcrypto coexistence (sanity checks attempt to guard this).
- **Study notes:** Important for compatibility behavior and migration off obsolete crypto.

### FILE: `sources/security/openssl/providers/nullprov.c`
- **Purpose:** Minimal **Null provider** that advertises metadata but no algorithms.
- **Important symbols/config:** `ossl_null_provider_init`, `null_dispatch_table`, `null_query` always returns `NULL`.
- **Dependencies:** Only core/provider parameter APIs and running-state helper.
- **Integration role:** Built-in placeholder provider; useful for provider framework behavior/testing and explicit “no implementations” scenarios.
- **Risks:** None significant in logic; intentionally inert.
- **Study notes:** Good baseline for understanding required provider dispatch surface.

### FILE: `sources/security/openssl/providers/prov_running.c`
- **Purpose:** Default provider health-state hooks.
- **Important symbols/config:** `ossl_set_error_state()` no-op; `ossl_prov_is_running()` always `1`.
- **Dependencies:** Declared through `prov/providercommon.h`.
- **Integration role:** Supplies default status behavior used by provider `GET_PARAMS` status reporting.
- **Risks:** Always-healthy default can mask provider-specific fault states unless overridden elsewhere.
- **Study notes:** Check provider-specific replacements in FIPS/non-default paths if investigating runtime status transitions.

### FILE: `sources/security/openssl/providers/stores.inc`
- **Purpose:** Macro include fragment registering STORE implementations.
- **Important symbols/config:** Requires `STORE` macro; adds `"file"` store and conditional `"org.openssl.winstore"` when `OPENSSL_NO_WINSTORE` is not set.
- **Dependencies:** Needs function tables `ossl_file_store_functions` / `ossl_winstore_store_functions`.
- **Integration role:** Included by provider registry files to emit provider-tagged store algorithm entries.
- **Risks:** Small but central: missing macro definition or missing store symbol breaks provider table compilation.
- **Study notes:** Compact example of OpenSSL’s include-fragment pattern for shared provider registry content.

