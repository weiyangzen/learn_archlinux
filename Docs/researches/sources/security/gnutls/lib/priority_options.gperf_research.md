# Research: sources/security/gnutls/lib/priority_options.gperf

Source group: `group-026629-500416b17cfa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/lib/pkix.asn`

- **Purpose:** Central ASN.1 schema module for PKIX/X.509, CMS/PKCS#7, PKCS#8/#10/#12, OCSP, policy, and TLS-related certificate extensions used by GnuTLS parsing/encoding.
- **Important symbols/configuration:** `Certificate`, `TBSCertificate`, `CertificateList`/`TBSCertList`, `GeneralName`, `Extensions`, `AlgorithmIdentifier`, `pkcs-7-*`, `pkcs-8-*`, `pkcs-10-*`, `OCSP*`, `NameConstraints`, `TlsFeatures`.
- **Dependencies/constraints:** Uses older ASN.1 compatibility patterns (`ANY`, parser workarounds for libtasn1, explicit comments noting substitutions like `directoryName` and `ResponderID` handling).
- **Integration role:** Provides wire-format contracts consumed by cert/key/PKCS/OCSP codepaths across the library.
- **Risks:** Heavy `ANY DEFINED BY` usage increases parser/validation burden; compatibility hacks may diverge from strict RFC semantics; typo-like field `badId` in `pkcs-12-SafeBag` should be verified.
- **Study notes:** Track which structures are intentionally “raw passthrough” (e.g., cert sets/CRLs in PKCS#7) vs fully parsed objects.

---

## FILE: `sources/security/gnutls/lib/prf.c`

- **Purpose:** Implements TLS PRF/exporter APIs across TLS≤1.2 and TLS 1.3 HKDF-based exporter semantics.
- **Important symbols/configuration:** `gnutls_prf_raw`, `gnutls_prf`, `gnutls_prf_rfc5705`, `gnutls_prf_early`, `_tls13_derive_exporter`.
- **Dependencies:** `version_entry_st` (`tls13_sem`), session security parameters (`master_secret`, randoms, PRF id), TLS 1.3 secret derivation helpers (`_tls13_derive_secret2`, `_tls13_expand_secret2`), hash helpers.
- **Integration role:** Used by applications/exporter consumers to derive keying material; bridges legacy PRF behavior and TLS1.3 exporter behavior.
- **Risks:** Strict mode checks can break callers expecting old semantics under TLS1.3; context framing rules (`context_size <= 65535`, length-prefixing in RFC5705 path) are easy to misuse.
- **Study notes:** Main branching axis is protocol version; TLS1.3 path avoids legacy PRF and enforces exporter-only behavior.

---

## FILE: `sources/security/gnutls/lib/priority.c`

- **Purpose:** Core priority-string parser and policy engine for protocol/cipher/KX/MAC/signature/group selection plus system-wide crypto policy loading.
- **Important symbols/configuration:** `gnutls_priority_init/init2/set/set_direct`, `pgroups` (`NORMAL`, `PFS`, `SECURE128`, etc.), `set_ciphersuite_list`, `_gnutls_resolve_priorities`, system config parser (`global_ini_handler`, `cfg_ini_handler`), `system_wide_config`.
- **Dependencies:** Algorithm registries (`cipher_to_entry`, `version_to_entry`, sign/hash security markers), `inih` parser, rwlock infra, global arrays in `algorithms.*`, `priority_options` table.
- **Integration role:** Decides negotiable protocol/ciphersuite set and verification profile; applies admin/system policy and runtime overrides before handshake.
- **Risks:** Global side effects in allowlist/blocklist modes modify shared algorithm state; correctness depends on lock discipline and initialization order; malformed policy strings/config can silently relax or over-restrict unless fail-on-invalid is set.
- **Study notes:** Two major flows: (1) parse user/default/system priority strings, (2) materialize consistent ciphersuite/signature/group sets after protocol/security filtering.

---

## FILE: `sources/security/gnutls/lib/priority_options.gperf`

- **Purpose:** Declarative keyword-to-handler mapping for `%OPTION` tokens in priority strings.
- **Important symbols/configuration:** `struct priority_options_st { name, func }`, entries like `COMPAT`, `NO_TICKETS`, `FORCE_ETM`, `PROFILE_*`, `SERVER_PRECEDENCE`.
- **Dependencies:** Consumed by generated `in_word_set()` lookup included from `priority_options.h`, handlers implemented in `priority.c`.
- **Integration role:** Extends priority-string grammar with behavioral toggles beyond simple algorithm enable/disable.
- **Risks:** Some options are intentional no-ops (`dummy_func`), which may confuse operators expecting effect.
- **Study notes:** Any new `%` option requires coordinated update of gperf source and handler implementation.

---

## FILE: `sources/security/gnutls/lib/privkey.c`

- **Purpose:** High-level private-key abstraction unifying X.509, PKCS#11, external callback-backed keys, signing/decryption, import/export, generation, and SPKI/signature parameter logic.
- **Important symbols/configuration:** `gnutls_privkey_import_*`, `gnutls_privkey_sign_*`, `privkey_sign_raw_data`, `_gnutls_privkey_update_spki_params`, `_gnutls_privkey_compatible_with_sig`, `gnutls_privkey_generate2`.
- **Dependencies:** PK backend (`pk.*`), x509 key APIs, PKCS#11 (optional), TPM/system URL loaders, sign algorithm registry, FIPS state transitions.
- **Integration role:** Main adapter layer between protocol handshake/signature selection and concrete key storage/providers.
- **Risks:** Ownership flags (`IMPORT_AUTO_RELEASE`, `IMPORT_COPY`) are easy to misuse; EXT callback contracts are strict and algorithm-dependent; RSA-PSS parameter/salt constraints can fail late if SPKI/flags mismatch.
- **Study notes:** Follow sign pipeline in order: resolve sign entry → derive/update SPKI params → hash/prep (or raw) → backend-specific sign.

---

## FILE: `sources/security/gnutls/lib/privkey_raw.c`

- **Purpose:** Raw parameter import/export helpers for RSA/DSA/DH/ECC/GOST on top of abstract private keys.
- **Important symbols/configuration:** `gnutls_privkey_export_*_raw2`, `gnutls_privkey_import_*_raw`, `_gnutls_privkey_get_mpis`, `_gnutls_params_get_*_raw`.
- **Dependencies:** MPI/key parameter conversion helpers and x509 private key raw import/export functions.
- **Integration role:** Interop layer for applications needing direct component-level key material (not ASN.1 wrappers).
- **Risks:** Exposes sensitive raw key components; caller memory handling and zeroization policy become critical.
- **Study notes:** In this snippet, `gnutls_privkey_import_rsa_raw()` passes `e1` twice to `gnutls_x509_privkey_import_rsa_raw2(..., e1, e1)` and ignores `e2`; verify against upstream because this looks defect-prone.

---

## FILE: `sources/security/gnutls/lib/profiles.c`

- **Purpose:** Maps certificate verification profile names/IDs to security parameter levels.
- **Important symbols/configuration:** static `profiles[]`, `_gnutls_profile_to_sec_level`, `gnutls_certificate_verification_profile_get_id/get_name`.
- **Dependencies:** profile and sec-param enums, case-insensitive compare utility.
- **Integration role:** Used by priority/config logic to enforce minimum verification profile/security level.
- **Risks:** Small table-driven module; risk is mainly mismatched mapping semantics if enums evolve.
- **Study notes:** SuiteB profiles intentionally map to higher sec-param levels than generic “High/Ultra” names imply.

---

## FILE: `sources/security/gnutls/lib/profiles.h`

- **Purpose:** Internal declarations for profile/security-level helpers and system-wide verification profile accessor.
- **Important symbols/configuration:** `_gnutls_profile_to_sec_level`, `_gnutls_get_system_wide_verification_profile`.
- **Dependencies:** `gnutls.h`, `x509.h` type definitions.
- **Integration role:** Shared interface between priority/config code and verification policy consumers.
- **Risks:** Minimal; correctness depends on matching implementation in `profiles.c`.
- **Study notes:** Marked `__GNUTLS_PURE__` for deterministic mapping helper.

---

## FILE: `sources/security/gnutls/lib/psk.c`

- **Purpose:** PSK credential lifecycle, setter/getter APIs, callbacks, hint/username retrieval, binder algorithm setup, and deprecated DH-parameter configuration for PSK modes.
- **Important symbols/configuration:** `gnutls_psk_allocate_*_credentials2` (binder algo), `gnutls_psk_set_*_credentials(_function[2|3])`, `gnutls_psk_server_get_username2`, `gnutls_psk_client_get_hint`.
- **Dependencies:** PSK auth internals (`auth/psk.*`), state/auth-info accessors, hex decode/path/file helpers, DH helpers.
- **Integration role:** Supplies PSK identities/keys to handshake code for client/server PSK and external PSK (RFC 9258-style flags via callback3).
- **Risks:** Username binary-vs-string handling can break callers (`get_username` returns NULL on embedded NUL); callback memory ownership must follow `gnutls_malloc`; TLS1.3 binder hash constraints (SHA-256/384) enforced at allocation.
- **Study notes:** Multiple callback generations exist for backward compatibility; use `*_function3` variants for explicit flags and non-string identities.

