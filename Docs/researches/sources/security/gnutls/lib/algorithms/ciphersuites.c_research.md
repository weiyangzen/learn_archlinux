# Research: sources/security/gnutls/lib/algorithms/ciphersuites.c

Source group: `group-026650-3d15d5ee1211`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/lib/algorithms/Makefile.am`
- **Purpose:** Builds internal `libgnutls_alg.la` from algorithm registry/lookup sources (`cert_types.c`, `ciphers.c`, `ciphersuites.c`, `ecc.c`, `kx.c`, `mac.c`, `protocols.c`, `publickey.c`, `secparams.c`, `sign.c`, `groups.c`).
- **Important config:** `AM_CPPFLAGS` wires include paths to `gl`, `lib/includes`, and parent `lib`; `ENABLE_MINITASN1` adds minitasn1 headers.
- **Dependencies:** `$(top_srcdir)/lib/common.mk`, automake/libtool conventions.
- **Integration role:** Central compilation unit for algorithm metadata used by handshake, credential checks, and API lookup helpers.
- **Risks/study notes:** Build feature flags (`ENABLE_*`) materially change runtime algorithm surface; include path duplication suggests legacy layering.

## FILE: `sources/security/gnutls/lib/algorithms/cert_types.c`
- **Purpose:** Maps certificate type enums to/from strings and exposes supported certificate type list.
- **Important symbols:** `gnutls_certificate_type_get_name/get_id/list`, `supported_certificate_types[]` (`X.509`, `RAWPK`).
- **Dependencies:** `c_strcasecmp`, GNUTLS cert-type enums.
- **Integration role:** Used by config parsing / API consumers that accept textual cert-type names.
- **Risks/study notes:** Very strict accepted aliases (`X.509`, `X509`, `RAWPK` only); static list is fixed and 0-terminated.

## FILE: `sources/security/gnutls/lib/algorithms/ciphers.c`
- **Purpose:** Canonical cipher registry plus lookup/query APIs (name/id/block/key/iv/tag/list).
- **Important symbols:** `algorithms[]` (`cipher_entry_st`), `gnutls_cipher_get_*`, `gnutls_cipher_list`, `_gnutls_cipher_to_entry`, `cipher_name_to_entry`.
- **Dependencies:** Backend capability checks via `_gnutls_cipher_exists`; `c_strcasecmp`.
- **Integration role:** Source of truth for cipher properties consumed by ciphersuite negotiation and record layer sizing.
- **Risks/study notes:**  
  - Includes legacy/insecure ciphers for compatibility (NULL, DES, RC4, RC2, etc.); availability gated at runtime.  
  - Comment requires manual sync with max-size constants elsewhere (`MAX_CIPHER_*`), easy maintenance trap.  
  - `gnutls_cipher_list()` uses static cached array and is explicitly not thread-safe.

## FILE: `sources/security/gnutls/lib/algorithms/ciphersuites.c`
- **Purpose:** Defines TLS/DTLS ciphersuite IDs and metadata; implements suite lookup and handshake selection logic.
- **Important symbols/config:**  
  - Macros `ENTRY`, `ENTRY_PRF`, `ENTRY_TLS13`; large `cs_algorithms[]` table.  
  - Feature gates: `ENABLE_DHE`, `ENABLE_ECDHE`, `ENABLE_PSK`, `ENABLE_ANON`, `ENABLE_SRP`, `ENABLE_GOST`.  
  - Negotiation functions: `_gnutls_figure_common_ciphersuite`, `_gnutls_get_client_ciphersuites`, `gnutls_cipher_suite_info`, `_gnutls_cipher_suite_get_id`.
- **Dependencies:** `state.h`, `dh.h`, auth modules, extension helpers (EtM / safe renegotiation), version/group/KX/cred helpers.
- **Integration role:** Core policy-meets-capability engine for client-advertised suites and server choice.
- **Risks/study notes:**  
  - Very large hand-maintained table; high regression risk when adding/removing suites.  
  - Contains many obsolete/insecure suites for compatibility; safety depends on priority filtering.  
  - Selection path is complex (version windows, credentials, group readiness, PSK binder PRF match, EtM constraints).

## FILE: `sources/security/gnutls/lib/algorithms/ecc.c`
- **Purpose:** ECC curve registry (including EdDSA, X25519/X448, optional GOST) and curve mapping helpers.
- **Important symbols:** `ecc_curves[]`, `gnutls_ecc_curve_list/get_id/get_name/get_oid/get_size/get_pk`, `_gnutls_ecc_bits_to_curve`, `_gnutls_ecc_curve_mark_disabled*`.
- **Dependencies:** PK backend probe `_gnutls_pk_curve_exists`, `pk.h`, build flags (`ENABLE_NON_SUITEB_CURVES`, `ENABLE_GOST`).
- **Integration role:** Curve capability surface for TLS groups, certificate parsing, and key-generation policy.
- **Risks/study notes:**  
  - Global mutable support flags (`supported`, `supported_revertible`) changed by system config; thread-safety concerns.  
  - Bit-to-curve chooser uses first-fit order and defaults (ECDSA→P-256, fallback Ed25519), so table order matters.

## FILE: `sources/security/gnutls/lib/algorithms/groups.c`
- **Purpose:** Supported-groups registry for TLS key share / named groups, including ECC, FFDHE, and optional PQ/hybrid groups.
- **Important symbols:** `supported_groups[]`, `_gnutls_tls_id_to_group`, `_gnutls_id_to_group`, `gnutls_group_list/get_id/get_name`, `_gnutls_group_expand`.
- **Dependencies:** ECC support checks, PK backend (`_gnutls_pk_exists`), FFDHE parameter objects, optional `HAVE_LEANCRYPTO`.
- **Integration role:** Bridge between TLS group IDs and internal key-exchange capabilities.
- **Risks/study notes:**  
  - Hybrid groups are validated component-wise; failure in any subgroup disables hybrid.  
  - Some PQ groups intentionally lack `.tls_id` (not standalone TLS groups).  
  - `gnutls_group_list()` uses static cache; not thread-safe.

## FILE: `sources/security/gnutls/lib/algorithms/kx.c`
- **Purpose:** Key-exchange algorithm registry, auth-module binding, credential mapping, and false-start eligibility checks.
- **Important symbols:** `cred_mappings[]`, `_gnutls_kx_algorithms[]`, `_gnutls_map_kx_get_cred`, `_gnutls_kx_auth_struct`, `_gnutls_kx_allows_false_start`, `_gnutls_kx_needs_dh_params`.
- **Dependencies:** External `mod_auth_st` structs from auth modules, group helpers, sec-param sizing.
- **Integration role:** Determines required credential types and KX behavior used during ciphersuite filtering/handshake.
- **Risks/study notes:**  
  - Includes legacy placeholder (`RSA-EXPORT` with `GNUTLS_KX_INVALID`) for priority-string compatibility.  
  - False-start gating depends on DH/ECC strength checks; subtle policy/security coupling.

## FILE: `sources/security/gnutls/lib/algorithms/mac.c`
- **Purpose:** Digest/MAC registry (hashes, HMAC OIDs, GMAC/CMAC/UMAC, placeholders), plus lookup/list/security-flag APIs.
- **Important symbols:** `hash_algorithms[]`, `gnutls_mac_get_*`, `gnutls_digest_get_*`, `gnutls_oid_to_digest/mac`, `_gnutls_digest_mark_insecure*`.
- **Dependencies:** Backend probes `_gnutls_mac_exists`, `_gnutls_digest_exists`; system-config compile guards.
- **Integration role:** Shared digest/MAC metadata for TLS ciphersuites, cert processing, and policy filtering.
- **Risks/study notes:**  
  - Mutable insecurity flags support allow/block listing; runtime policy can diverge from defaults.  
  - Legacy algorithms are present and marked insecure rather than removed.  
  - Static cached lists are not thread-safe.

## FILE: `sources/security/gnutls/lib/algorithms/protocols.c`
- **Purpose:** Protocol version registry (SSL3/TLS/DTLS) and session-specific version selection utilities.
- **Important symbols:** `sup_versions[]`, `_gnutls_version_lowest/max`, `_gnutls_write_supported_versions`, `_gnutls_nversion_is_supported`, `gnutls_protocol_get_*`.
- **Dependencies:** Session priority structures, transport mode, allowlisting mode, compile flag `ENABLE_SSL3`.
- **Integration role:** Governs version negotiation boundaries and extension encoding (`supported_versions`).
- **Risks/study notes:**  
  - Global mutable supported flags via config APIs; not purely compile-time.  
  - TLS1.3 handling uses `only_extension`/`tls13_sem` semantics and fallback logic to legacy max versions.  
  - Static protocol lists are cached and not thread-safe.

## FILE: `sources/security/gnutls/lib/algorithms/publickey.c`
- **Purpose:** PK algorithm registry/OID mapping and KX↔PK compatibility (including key-usage semantics).
- **Important symbols:** `pk_mappings[]`, `pk_algorithms[]`, `_gnutls_kx_supports_pk(_usage)`, `gnutls_pk_list/get_id/get_name/get_oid`, `_gnutls_oid_to_pk_and_curve`.
- **Dependencies:** PK backend existence checks, ECC curve constants, x509 OID constants.
- **Integration role:** Certificate/key compatibility enforcement during ciphersuite auth selection and parser mappings.
- **Risks/study notes:**  
  - Multiple aliases/duplicate OIDs for compatibility; first-match behavior matters.  
  - Includes PQ entries (ML-KEM/ML-DSA) with mixed OID availability.  
  - `gnutls_pk_get_id()` uses exact `strcmp` (not case-insensitive), unlike many other `*_get_id` helpers.

## FILE: `sources/security/gnutls/lib/algorithms/secparams.c`
- **Purpose:** Maps abstract security levels to concrete key sizes (RSA/DH/DSA/ECC/ML-DSA) and symmetric strength.
- **Important symbols:** `sec_params[]`, `gnutls_sec_param_to_pk_bits`, `gnutls_pk_bits_to_sec_param`, `_gnutls_pk_bits_to_sha_hash`, `_gnutls_pk_bits_to_subgroup_bits`.
- **Dependencies:** PK type macros (`IS_EC`, `IS_ML_DSA`, etc.), optional `ENABLE_FIPS140` profile differences.
- **Integration role:** Central policy conversion used by key generation, false-start checks, and signature hash sizing decisions.
- **Risks/study notes:**  
  - Threshold tables are policy-sensitive and easy to drift from external guidance if not reviewed.  
  - FIPS/non-FIPS builds produce different “Legacy/Medium” mappings.

## FILE: `sources/security/gnutls/lib/algorithms/sign.c`
- **Purpose:** Signature algorithm registry (RSA-PKCS1/PSS, ECDSA variants, EdDSA, GOST, SHA3, ML-DSA, legacy) with TLS AID mapping and security classification.
- **Important symbols:** `sign_algorithms[]`, `gnutls_sign_get_*`, `gnutls_sign_is_secure2`, `_gnutls_tls_aid_to_sign`, `_gnutls_sign_to_tls_aid`, `gnutls_pk_to_sign`, `gnutls_sign_supports_pk_algorithm`.
- **Dependencies:** Digest security checks from `mac.c`, PK compatibility helpers, TLS version signature semantics (`SIG_SEM_*`).
- **Integration role:** Drives cert verification policy, signature negotiation, and TLS1.2/1.3 signature-scheme interoperability.
- **Risks/study notes:**  
  - Same TLS AID reused with different semantic masks for TLS1.2 vs TLS1.3 ECDSA entries; version context is critical.  
  - Runtime allow/block list can downgrade/upgrade signature security flags globally.  
  - Contains intentionally insecure legacy signatures for compatibility; callers must enforce policy flags.

