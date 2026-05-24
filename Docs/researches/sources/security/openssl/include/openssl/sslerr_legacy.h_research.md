# Research: sources/security/openssl/include/openssl/sslerr_legacy.h

Source group: `group-027027-10dde99e10a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/include/openssl/ssl.h.in`

- **Purpose:** Main public libssl umbrella header and API surface for TLS/DTLS/QUIC in OpenSSL; this `.in` file is template-generated during build.
- **Important symbols/config:**  
  - Protocol/session constants (`SSL_SESSION_ASN1_VERSION`, session/cache limits, handshake state enum `OSSL_HANDSHAKE_STATE`).  
  - Cipher-selection text tokens (`SSL_TXT_*`, default cipher macros) and deprecated compatibility aliases.  
  - Option/mode bitmasks (`SSL_OP_*`, `SSL_MODE_*`, cert/chain flags, verify flags).  
  - Extension framework (`SSL_EXT_*` context bits, custom extension callbacks).  
  - Huge control plane via `SSL_ctrl`/`SSL_CTX_ctrl` + `SSL_CTRL_*` IDs with macro wrappers.  
  - Feature APIs: ALPN/NPN, PSK, SRP (mostly deprecated), CT, DANE, early data, keylog, cert compression, raw public keys, QUIC streams/listeners/polling/value accessors.
- **Dependencies:** Pulls in broad crypto/X509/BIO/config headers plus `sslerr.h`, `prov_ssl.h`, and protocol headers (`ssl2.h`, `ssl3.h`, `tls1.h`, `dtls1.h`, `quic.h`, `srtp.h`). Uses generated stack macros from `stackhash` (`generate_stack_macros`, `generate_const_stack_macros`).
- **Integration role:** Canonical ABI contract for applications/bindings; most high-level setters/getters are macro veneers over `SSL_ctrl` command IDs, tying public API to internal dispatch.
- **Risks:**  
  - Macro-heavy API can hide type/ownership mistakes and command misuse.  
  - Many deprecated/legacy aliases and no-op compatibility macros can mislead audits.  
  - Security-footgun options exist (`ALLOW_UNSAFE_LEGACY_RENEGOTIATION`, `NO_ANTI_REPLAY`, key logging).  
  - Feature availability is highly compile-time gated (`OPENSSL_NO_*`), so portability depends on build config.
- **Study notes:** Start by grouping APIs by object (`SSL_CTX`, `SSL`, `SSL_SESSION`), then map each macro wrapper to its `SSL_CTRL_*` value and implementation path in `ssl/`. Track deprecation guards carefully.

---

## `sources/security/openssl/include/openssl/ssl2.h`

- **Purpose:** Minimal legacy compatibility header for SSLv2 identifiers.
- **Important symbols/config:** `SSL2_VERSION`, `SSL2_MT_CLIENT_HELLO`, plus deprecated `HEADER_SSL2_H` marker guard.
- **Dependencies:** Only `openssl/macros.h`.
- **Integration role:** Keeps old constants available for source compatibility even though SSLv2 protocol support is obsolete.
- **Risks:** Presence can be mistaken for active SSLv2 support; should be treated as compatibility-only.
- **Study notes:** Cross-check any usage as technical debt candidate.

---

## `sources/security/openssl/include/openssl/ssl3.h`

- **Purpose:** SSLv3/TLS record/message/cipher constant definitions used by libssl internals and compatibility APIs.
- **Important symbols/config:**  
  - Legacy cipher IDs/names (`SSL3_CK_*`, `SSL3_RFC_*`, `SSL3_TXT_*`).  
  - Record/message layout sizes (`SSL3_RT_*`, max lengths, overhead macros).  
  - Alert/message type codes (`SSL3_AD_*`, `SSL3_MT_*`, DTLS verify request code).  
  - Flags and change-cipher markers (`TLS1_FLAGS_*`, `SSL3_CC_*`).
- **Dependencies:** Includes `comp.h`, `buffer.h`, `evp.h`, and `ssl.h`.
- **Integration role:** Supplies protocol constants consumed across handshake/record-layer code and macro aliases exposed via `ssl.h`.
- **Risks:** Mixes modern and obsolete protocol artifacts; developers may accidentally rely on insecure legacy cipher labels.
- **Study notes:** Treat as constant catalog; behavior lives elsewhere. Pay attention to comments marking removed/unused flags.

---

## `sources/security/openssl/include/openssl/sslerr.h`

- **Purpose:** Generated public reason-code list for SSL error reporting.
- **Important symbols/config:** Large `SSL_R_*` integer namespace covering handshake, cert, extension, QUIC, stream, and config failures.
- **Dependencies:** `opensslconf.h`, `symhacks.h`, and `sslerr_legacy.h`.
- **Integration role:** Stable symbolic mapping used with OpenSSL error stack APIs and diagnostics.
- **Risks:** Numeric stability matters for external consumers; regenerated file should not be hand-edited.
- **Study notes:** Use symbolic names in code/tests; avoid coupling logic to numeric values.

---

## `sources/security/openssl/include/openssl/sslerr_legacy.h`

- **Purpose:** Backward-compat error-symbol header preserving pre-3.0 SSL function/reason macros.
- **Important symbols/config:**  
  - Deprecated loader `ERR_load_SSL_strings()`.  
  - Huge list of `SSL_F_*` function-code macros set to `0` (placeholder compatibility).  
  - Older `SSL_R_SSLV3_*` aliases under deprecated 4.0 guard.
- **Dependencies:** `macros.h`, `symhacks.h`.
- **Integration role:** Lets legacy source compile without restoring old function-code semantics.
- **Risks:** `SSL_F_* == 0` can mislead tooling/users expecting meaningful function IDs.
- **Study notes:** Prefer modern reason-code workflows; treat this header as migration shim.

---

## `sources/security/openssl/include/openssl/stack.h`

- **Purpose:** Generic dynamic stack container API (`OPENSSL_STACK`) underpinning typed `STACK_OF(...)` abstractions.
- **Important symbols/config:** CRUD/search/sort/copy APIs (`OPENSSL_sk_*`), callback types for compare/free/copy, optional thunk customization, deprecated short-name aliases (`sk_*`).
- **Dependencies:** `openssl/macros.h`.
- **Integration role:** Core utility container used throughout OpenSSL object collections (cert chains, cipher lists, etc.).
- **Risks:** `void*`-based API requires strict ownership/type discipline; incorrect free/copy callbacks can corrupt memory.
- **Study notes:** Follow `STACK_OF(type)` wrappers when possible to reduce casting and misuse.

---

## `sources/security/openssl/include/openssl/store.h`

- **Purpose:** Public OSSL_STORE framework for URI/BIO-based loading of keys/certs/CRLs and related objects.
- **Important symbols/config:**  
  - Context lifecycle (`OSSL_STORE_open[_ex]`, `load`, `eof`, `error`, `close`, `attach`, `delete`).  
  - `OSSL_STORE_INFO` typed object model and getters.  
  - Search API (`OSSL_STORE_SEARCH_*`, `expect`, `find`).  
  - Provider-era loader fetch APIs plus deprecated custom-loader registration APIs.
- **Dependencies:** `types.h`, `pem.h`, `storeerr.h`, stdarg.
- **Integration role:** Unifies object retrieval across schemes/providers; bridge between high-level apps and provider-backed loaders.
- **Risks:** URI-scheme behavior varies; `OSSL_STORE_attach` explicitly marked unsafe depending on BIO source; deprecated loader registration path is legacy.
- **Study notes:** Prefer `*_open_ex` + provider fetch model; validate supported search types per loader.

---

## `sources/security/openssl/include/openssl/storeerr.h`

- **Purpose:** Generated reason codes for OSSL_STORE errors.
- **Important symbols/config:** `OSSL_STORE_R_*` constants for scheme validation, loader availability, content-type mismatch, search constraints, passphrase/UI failures.
- **Dependencies:** `opensslconf.h`, `symhacks.h`, `cryptoerr_legacy.h`.
- **Integration role:** Diagnostic namespace for STORE subsystem error stack entries.
- **Risks:** Same generated-file caveat; avoid hardcoding numeric values in external logic.
- **Study notes:** Useful for triaging URI/loader misconfiguration and PKCS12/password handling failures.

---

## `sources/security/openssl/include/openssl/symhacks.h`

- **Purpose:** Platform-specific symbol-name remapping hacks for case-insensitive linkers (notably VMS).
- **Important symbols/config:** Conditional `#define` aliases such as `ERR_load_CRYPTO_strings` remap and EC parameter d2i/i2d remaps.
- **Dependencies:** `macros.h`, `e_os2.h`.
- **Integration role:** Compatibility glue to avoid symbol collisions during linking on affected platforms.
- **Risks:** Macro remapping can complicate symbol tracing/debugging and static analysis.
- **Study notes:** Mostly irrelevant on mainstream Unix/Linux; important when diagnosing VMS-specific build/link issues.

---

## `sources/security/openssl/include/openssl/thread.h`

- **Purpose:** Small public API for querying thread support and controlling max thread usage per library context.
- **Important symbols/config:** Support flags (`OSSL_THREAD_SUPPORT_FLAG_*`), `OSSL_get_thread_support_flags`, `OSSL_set_max_threads`, `OSSL_get_max_threads`.
- **Dependencies:** `openssl/types.h`.
- **Integration role:** Config/inspection hook for OpenSSL-internal parallelism policies tied to `OSSL_LIB_CTX`.
- **Risks:** Behavior can be platform/build dependent; max-thread setting semantics depend on provider/core implementation.
- **Study notes:** Check runtime flags before assuming thread-pool/default-spawn capabilities.

---

## `sources/security/openssl/include/openssl/tls1.h`

- **Purpose:** TLS protocol constants and extension/ciphersuite catalog, plus TLS-specific API helpers layered on `ssl.h`.
- **Important symbols/config:**  
  - Version and alert constants (`TLS1_*`, `TLS13_*`).  
  - Extension type IDs (`TLSEXT_TYPE_*`, incl. ALPN, key_share, ECH, QUIC transport params).  
  - Signature/hash IDs, cert-type IDs, fragment-length modes.  
  - Massive ciphersuite ID/name tables (`TLS1_CK_*`, `TLS1_RFC_*`, `TLS1_TXT_*`).  
  - APIs for SNI, key exporters, sigalg introspection, OCSP/ticket callbacks, max fragment length.
- **Dependencies:** `buffer.h`, `x509.h`, `prov_ssl.h`.
- **Integration role:** Shared constant namespace for TLS handshake/extension logic and application configuration.
- **Risks:** Very large legacy cipher namespace includes obsolete/insecure suites; compile-time gates (`OPENSSL_NO_ECH`, deprecated guards) alter visible API.
- **Study notes:** Separate modern TLS 1.3 relevant symbols from legacy catalogs to reduce audit noise.

---

## `sources/security/openssl/include/openssl/trace.h`

- **Purpose:** Public tracing subsystem API/macros for categorized runtime diagnostics.
- **Important symbols/config:**  
  - Category IDs (`OSSL_TRACE_CATEGORY_*`) and name/number lookups.  
  - Channel/callback registration (`OSSL_trace_set_channel`, `OSSL_trace_set_callback`) with prefix/suffix.  
  - Producer API (`OSSL_trace_begin/end`, `OSSL_trace_enabled`) and convenience macros (`OSSL_TRACE_BEGIN/END`, `OSSL_TRACE*`, `OSSL_TRACE_STRING`).
- **Dependencies:** `stdarg.h`, `openssl/bio.h`.
- **Integration role:** Uniform debug/observability channel across crypto, TLS, provider, store, etc., with compile-time dead-code elimination when tracing disabled.
- **Risks:** Mispaired begin/end (or early returns without cancel) can break trace flow; callbacks must obey write contract.
- **Study notes:** Prefer macro wrappers for safety; use per-category channels for cleaner structured logs.

