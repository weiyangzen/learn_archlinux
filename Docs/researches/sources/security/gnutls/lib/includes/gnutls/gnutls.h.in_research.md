# Research: sources/security/gnutls/lib/includes/gnutls/gnutls.h.in

Source group: `group-026660-67c23ee6aeb4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/security/gnutls/lib/includes/gnutls/abstract.h](/home/sansha/Github/learn_archlinux/sources/security/gnutls/lib/includes/gnutls/abstract.h)
- **Purpose:** High-level abstract key/certificate API layer bridging raw key material, X.509/OpenPGP/PKCS#11/TPM objects, and TLS certificate callbacks.
- **Important symbols/configuration:** `gnutls_pubkey_*`, `gnutls_privkey_*`, `gnutls_pcert_st`, callback typedef families (`*_sign_*`, `*_decrypt_*`, `*_info_func`), flags (`gnutls_privkey_flags_t`, `gnutls_pubkey_flags_t`), and cert retrieval v2/v3 callbacks.
- **Dependencies:** Includes `gnutls.h`, `x509.h`, `pkcs11.h`, `openpgp.h`, `tpm.h`; heavily uses opaque types from those headers.
- **Integration role:** Main adapter used by credential loading, custom HSM/external key engines, cert selection callbacks, and signing/verification paths.
- **Risks:** Many flag combinations and callback contracts; misuse can cause algorithm mismatch, unsafe signature mode selection (TLS1 RSA/PSS/reproducible flags), lifecycle bugs (`AUTO_RELEASE`, deinit callbacks), or key-usage inconsistencies.
- **Study notes:** Track migration path from legacy retrieval callback to `retrieve_function2/3`; map which APIs own returned `gnutls_datum_t` buffers.

## [sources/security/gnutls/lib/includes/gnutls/compat.h](/home/sansha/Github/learn_archlinux/sources/security/gnutls/lib/includes/gnutls/compat.h)
- **Purpose:** Backward-compatibility shim for old GnuTLS type names, macros, and deprecated functions.
- **Important symbols/configuration:** `_GNUTLS_GCC_ATTR_DEPRECATED`, legacy typedef aliases (`gnutls_cipher_algorithm`, etc.), renamed OpenPGP/X509 macros, deprecated random getters, old compression API declarations.
- **Dependencies:** Depends on core type declarations from `gnutls.h`; included at end of `gnutls.h`.
- **Integration role:** Keeps older applications building with deprecation warnings rather than hard breaks.
- **Risks:** Encourages continued use of obsolete/insecure API patterns (e.g., deprecated signing helper, compression interfaces); include-order dependence if used standalone.
- **Study notes:** Treat this as transition-only surface; prefer canonical names/APIs in new code.

## [sources/security/gnutls/lib/includes/gnutls/crypto.h](/home/sansha/Github/learn_archlinux/sources/security/gnutls/lib/includes/gnutls/crypto.h)
- **Purpose:** Low-level cryptographic primitives API (cipher/AEAD/hash/HMAC/KDF/RNG) independent from full TLS session flow.
- **Important symbols/configuration:** Handles (`gnutls_cipher_hd_t`, `gnutls_aead_cipher_hd_t`, `gnutls_hash_hd_t`, `gnutls_hmac_hd_t`), `GNUTLS_CIPHER_PADDING_PKCS7`, HKDF/PBKDF2 helpers, RNG levels (`gnutls_rnd_level_t`), BER/RS encode/decode helpers.
- **Dependencies:** Includes `gnutls.h` for algorithm enums and common structs.
- **Integration role:** Utility layer for protocol internals and external apps needing libgnutls crypto without handshake/session APIs.
- **Risks:** Buffer sizing correctness is caller-owned in many APIs (`*_encrypt2/3`, AEAD tag sizing, hash output length); deprecated crypto registration hooks can produce backend inconsistency.
- **Study notes:** Distinguish stateful handle APIs from one-shot (`*_fast`) APIs; verify nonce/tag requirements per MAC/AEAD algorithm.

## [sources/security/gnutls/lib/includes/gnutls/dtls.h](/home/sansha/Github/learn_archlinux/sources/security/gnutls/lib/includes/gnutls/dtls.h)
- **Purpose:** DTLS-specific transport/retransmission/cookie controls layered on generic session API.
- **Important symbols/configuration:** MTU and timeout setters/getters, cookie helpers (`gnutls_dtls_cookie_send/verify`), `gnutls_dtls_prestate_st`, `GNUTLS_COOKIE_KEY_SIZE`.
- **Dependencies:** Includes `gnutls.h`; uses transport callbacks/types from core header.
- **Integration role:** Required for datagram handshake hardening (anti-spoof cookie exchange) and packet sizing.
- **Risks:** Incorrect MTU or timeout configuration can cause fragmentation/liveness failures; cookie key handling quality impacts DoS resistance.
- **Study notes:** Understand handshake flow: cookie verify → prestate set → normal handshake.

## [sources/security/gnutls/lib/includes/gnutls/gnutls.h.in](/home/sansha/Github/learn_archlinux/sources/security/gnutls/lib/includes/gnutls/gnutls.h.in)
- **Purpose:** Primary public API template for libgnutls (session lifecycle, algorithms, credentials, record layer, extensions, error codes, global config).
- **Important symbols/configuration:** Massive enum surface (`*_algorithm_t`, protocol/cert/sign/group/fips/etc.), init flags (`gnutls_init_flags_t`), credential APIs, transport hooks, extension registration, anti-replay, FIPS modes, exhaustive `GNUTLS_E_*` codes.
- **Dependencies:** Base system types plus many opaque structs referenced by specialized headers; includes `compat.h` at end.
- **Integration role:** Central contract every other public header builds on; generated into final `gnutls.h` via `@VERSION@`/`@DEFINE_IOVEC_T@` substitutions.
- **Risks:** Large compatibility surface with legacy aliases and deprecated semantics; many security-sensitive knobs (early data, replay protection, key share strategy, verification flags) are easy to misconfigure.
- **Study notes:** For maintainability, treat this as API map: session APIs, credential APIs, helper utilities, and policy controls should be studied as separate clusters.

## [sources/security/gnutls/lib/includes/gnutls/gnutlsxx.h](/home/sansha/Github/learn_archlinux/sources/security/gnutls/lib/includes/gnutls/gnutlsxx.h)
- **Purpose:** C++ wrapper around C API with RAII-style classes and exception-based error handling; can be header-only.
- **Important symbols/configuration:** `gnutls::session`/`client_session`/`server_session`, credential wrapper classes, `gnutls::exception`, `RETWRAP`, `GNUTLS_GNUTLSXX_NO_HEADERONLY`.
- **Dependencies:** Includes `<gnutls/gnutls.h>` and uses nearly all core C APIs.
- **Integration role:** Convenience facade for C++ consumers; preserves legacy separate C++ library mode while defaulting to header-only for newer versions.
- **Risks:** Exception model may conflict with no-exception projects; some wrappers expose legacy/deprecated C features (compression/auth flows); API parity is incomplete vs full C surface.
- **Study notes:** Verify ownership/lifetime semantics in wrappers and callback bridge code (`DB` adapter) before extending.

## [sources/security/gnutls/lib/includes/gnutls/hpke.h](/home/sansha/Github/learn_archlinux/sources/security/gnutls/lib/includes/gnutls/hpke.h)
- **Purpose:** Public HPKE API (RFC 9180-style structure) for sender/receiver setup, seal/open, export, and deterministic key derivation.
- **Important symbols/configuration:** Enums for KEM/KDF/AEAD/mode/role, opaque `gnutls_hpke_context_t`, operations `init/encap/seal/decap/open/export`, `GNUTLS_HPKE_AEAD_EXPORT_ONLY`.
- **Dependencies:** Includes `gnutls.h`; uses `gnutls_pubkey_t`/`gnutls_privkey_t` and `gnutls_datum_t`.
- **Integration role:** Adds modern hybrid public-key encryption capability outside TLS record API.
- **Risks:** Mode-specific parameter requirements (`psk`, sender auth key) are caller-enforced at API boundary; misuse can silently weaken authenticity/confidentiality expectations.
- **Study notes:** Map each mode (`BASE/PSK/AUTH/AUTH_PSK`) to required inputs and validate context reuse rules in implementation.

## [sources/security/gnutls/lib/includes/gnutls/ocsp.h](/home/sansha/Github/learn_archlinux/sources/security/gnutls/lib/includes/gnutls/ocsp.h)
- **Purpose:** OCSP request/response parsing, creation, verification, and inspection APIs.
- **Important symbols/configuration:** OCSP status/verify enums, request and response opaque handles (`gnutls_ocsp_req_t`, `gnutls_ocsp_resp_t`), nonce OID constant, direct vs trust-list verification functions.
- **Dependencies:** Includes `gnutls.h` and `x509.h`; depends on X.509 trust list and cert objects.
- **Integration role:** Certificate revocation/status validation path for TLS and tooling.
- **Risks:** Verification result is bitmask-based and must be fully interpreted; relying on status without signature/trust checks is unsafe.
- **Study notes:** Distinguish transport-level OCSP stapling APIs in `gnutls.h` from object-level OCSP parsing/verification here.

## [sources/security/gnutls/lib/includes/gnutls/openpgp.h](/home/sansha/Github/learn_archlinux/sources/security/gnutls/lib/includes/gnutls/openpgp.h)
- **Purpose:** Legacy OpenPGP cert/private-key/keyring API surface.
- **Important symbols/configuration:** OpenPGP format enum, key ID constants/types, extensive `gnutls_openpgp_*` API set, all marked deprecated, plus credential attachment helpers.
- **Dependencies:** Includes `gnutls.h`; reuses core key/cert and credential types.
- **Integration role:** Backward compatibility for historical OpenPGP workflows.
- **Risks:** Entire interface is deprecated; continuing use increases maintenance and security-policy drift risk versus abstract key APIs.
- **Study notes:** Prefer `gnutls_pubkey_t`/`gnutls_privkey_t` import/export paths from `abstract.h` for new work.

