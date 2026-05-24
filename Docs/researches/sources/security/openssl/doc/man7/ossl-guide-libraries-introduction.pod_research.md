# Research: sources/security/openssl/doc/man7/ossl-guide-libraries-introduction.pod

Source group: `group-027002-f5e852eda490`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/doc/man7/life_cycle-pkey.pod`
- **Purpose:** Defines the canonical state machine for `EVP_PKEY_CTX` operation flow in provider-era OpenSSL (allocation, operation init/use, free).
- **Important symbols/config:** States `start/newed/.../freed`; init+run pairs like `EVP_PKEY_sign_init`→`EVP_PKEY_sign`, `*_verify*`, `*_encrypt*`, `*_decrypt*`, `*_derive*`, `*_encapsulate*`, `*_decapsulate*`, `*_paramgen*`, `*_keygen*`, `EVP_PKEY_gen`; terminal `EVP_PKEY_CTX_free`.
- **Dependencies:** Tied to EVP PKEY APIs and provider PKEY interface (OpenSSL 3.0+); links to per-operation manpages.
- **Integration role:** Serves as normative transition reference for callers, tests, and future enforcement logic in EVP.
- **Risks:** Note says enforcement is future-facing; legacy code may rely on currently tolerated invalid call ordering and later break.
- **Study notes:** Treat it as a transition contract table; especially useful for building static checks around init/use sequencing.

## `sources/security/openssl/doc/man7/life_cycle-rand.pod`
- **Purpose:** Specifies RAND context lifecycle and legal call transitions.
- **Important symbols/config:** States `start`, `newed`, `instantiated`, `uninstantiated`, `freed`; key calls `EVP_RAND_CTX_new`, `EVP_RAND_instantiate`, `EVP_RAND_generate`, `EVP_RAND_uninstantiate`, `EVP_RAND_CTX_free`, and param APIs.
- **Dependencies:** Provider RAND interface (`provider-rand(7)`, `EVP_RAND(3)`).
- **Integration role:** Canonical sequencing model for DRBG/PRNG use through EVP RAND contexts.
- **Risks:** Future strict enforcement may surface sequencing bugs (e.g., generate before instantiate).
- **Study notes:** Internalize instantiate/generate/uninstantiate loop; param get/set allowed in most non-start states.

## `sources/security/openssl/doc/man7/openssl-core.h.pod`
- **Purpose:** High-level index of core provider-bridge public types.
- **Important symbols/config:** `OSSL_DISPATCH`, `OSSL_ITEM`, `OSSL_ALGORITHM`, `OSSL_PARAM`, `OSSL_CALLBACK`, `OSSL_PASSPHRASE_CALLBACK`.
- **Dependencies:** Companion `openssl/core_dispatch.h`.
- **Integration role:** Entry point for provider-facing ABI concepts minimizing internal-structure coupling.
- **Risks:** Minimal detail here; must consult linked type manpages for semantics/lifetime.
- **Study notes:** Use as map, not spec.

## `sources/security/openssl/doc/man7/openssl-core_dispatch.h.pod`
- **Purpose:** Documents naming scheme for provider operation/dispatch IDs and function type mapping.
- **Important symbols/config:** Macros `OSSL_OP_<opname>` and `OSSL_FUNC_<opname>_<funcname>` (note typo “dipatch” in text).
- **Dependencies:** Provider framework (`provider(7)`), core dispatch header.
- **Integration role:** Defines how libcrypto and providers agree on function table wiring.
- **Risks:** Dispatch-number mismatch or macro misuse leads to provider handshake failures.
- **Study notes:** Keep op macro and function macro namespaces aligned per operation.

## `sources/security/openssl/doc/man7/openssl-core_names.h.pod`
- **Purpose:** Explains that `core_names.h` contains practical shared name macros for params/algorithms.
- **Important symbols/config:** `OSSL_PARAM` name macros; caveat that this is not a global registry.
- **Dependencies:** Provider manuals (`default`, `FIPS`, `legacy`) and per-algorithm docs.
- **Integration role:** Compatibility aid for providers implementing OpenSSL-supported algorithm variants.
- **Risks:** Assuming completeness is a trap; third-party providers must define their own names where needed.
- **Study notes:** Treat as interoperability baseline, not authoritative universe.

## `sources/security/openssl/doc/man7/openssl-env.pod`
- **Purpose:** Central catalog of environment variables affecting OpenSSL libs/tools, including security-sensitive classification.
- **Important symbols/config:** Major vars include `OPENSSL_CONF`, `OPENSSL_MODULES`, `OPENSSL_TRACE`, `QLOGDIR`, `OSSL_QFILTER`, `SSLKEYLOGFILE`, `RANDFILE`, `SSL_CERT_*`, CPU capability vars, and deprecated history vars.
- **Dependencies:** Cross-links many subsystems (RAND, provider loading, QUIC qlog, tracing, cert lookup, scripts).
- **Integration role:** Operational/runtime override reference for deployments, debugging, and test harnesses.
- **Risks:** Misconfigured sensitive vars can weaken security; setuid/setgid suppression behavior is critical; `SSLKEYLOGFILE` explicitly high risk.
- **Study notes:** Distinguish “security-sensitive” vs non-sensitive handling; note historical removals like `OPENSSL_ENGINES` (removed in 4.0).

## `sources/security/openssl/doc/man7/openssl-glossary.pod`
- **Purpose:** Defines shared vocabulary used across OpenSSL 3.x docs.
- **Important symbols/config:** Terms around providers, fetching (implicit/explicit), properties/query strings, contexts, encoding formats (DER/PEM/PKCS#8/SPKI), and provider types.
- **Dependencies:** Points to core manpages (`crypto(7)`, `provider(7)`, provider docs, property docs).
- **Integration role:** Reduces ambiguity in guide/reference docs; especially useful for migration to provider/fetch model.
- **Risks:** Concept drift if readers map terms to pre-3.0 mental models.
- **Study notes:** Fetching/property/context definitions are foundational for understanding modern EVP behavior.

## `sources/security/openssl/doc/man7/openssl-qlog.pod`
- **Purpose:** Documents unstable QUIC qlog tracing support and runtime controls.
- **Important symbols/config:** `QLOGDIR` enables logging; `OSSL_QFILTER` ABNF filter syntax; `.sqlog` JSON-SEQ output; supported event families (`connectivity`, `transport`, `recovery`).
- **Dependencies:** QUIC stack, `openssl-env(7)`, external tooling like qvis, build flag `no-unstable-qlog`.
- **Integration role:** Diagnostics/observability for QUIC packet/frame/loss behavior.
- **Risks:** Explicit format instability across releases (even non-major); no API control, env-var-only; incomplete event coverage.
- **Study notes:** Prioritize filter grammar and stability caveat; compatibility goal tracks qvis rather than latest drafts.

## `sources/security/openssl/doc/man7/openssl-quic-concurrency.pod`
- **Purpose:** Defines QUIC domain concept and concurrency models (SCM/CCM/TACM), plus blocking-resource behavior.
- **Important symbols/config:** Domain flags `SSL_DOMAIN_FLAG_SINGLE_THREAD`, `MULTI_THREAD`, `THREAD_ASSISTED`, `BLOCKING`, `LEGACY_BLOCKING`; defaults depend on SSL method and build threading support.
- **Dependencies:** `SSL_new_domain(3)`, `SSL_CTX_set/get_domain_flags(3)`, QUIC event APIs (`SSL_handle_events`, timeout/poll APIs).
- **Integration role:** Core decision document for threading model, latency behavior, and OS resource footprint in QUIC apps.
- **Risks:** Legacy blocking mode is compatibility-only and unsafe for contended multithreading; defaults may change across releases; typo-prone flag names in prose (`MULTI_THREADED`, `BLOCCKING` appear inconsistent).
- **Study notes:** Treat concurrency choice as explicit architecture decision at init time; cannot mutate after domain creation.

## `sources/security/openssl/doc/man7/openssl-quic.pod`
- **Purpose:** Comprehensive QUIC usage contract for libssl users (modes, API semantic changes, migration guidance, new APIs).
- **Important symbols/config:** Methods `OSSL_QUIC_client_method`, `..._client_thread_method`, `..._server_method`; default-stream vs multi-stream (`SSL_set_default_stream_mode`); event-loop APIs (`SSL_handle_events`, `SSL_get_event_timeout`, `SSL_net_*_desired`); QUIC-specific stream/listener/domain APIs.
- **Dependencies:** Datagram BIO ecosystem (`BIO_s_datagram`, `BIO_s_dgram_pair`, `BIO_sendmmsg/recvmmsg`), ALPN, shutdown APIs, concurrency doc.
- **Integration role:** Primary integration spec for converting TLS-style apps to QUIC and for building native QUIC apps.
- **Risks:** Common migration traps: using stream-buffer BIO filters, assuming socket blocking controls SSL blocking, missing ALPN, relying on `SSL_want*` as network readiness, incomplete unsupported-feature awareness.
- **Study notes:** Strongly prefer multi-stream for new work; for app-driven loops, follow poll-descriptor + timeout cadence exactly.

## `sources/security/openssl/doc/man7/openssl-threads.pod`
- **Purpose:** High-level thread-safety guidance and caveats for OpenSSL objects/functions.
- **Important symbols/config:** Reference counting (`*_up_ref`, `*_free`), ownership conventions (`set0/get0/set1/get1`), factory object caveat (`SSL_CTX` after `SSL_new`), mention of thread APIs like `CRYPTO_THREAD_run_once`.
- **Dependencies:** Applies across libcrypto/libssl object models.
- **Integration role:** Policy-level guardrail for safe concurrent usage and lifecycle management.
- **Risks:** “Most objects are not safe for simultaneous mutation/use”; docs admit incompleteness; some APIs lack locking.
- **Study notes:** Differentiate function-level thread safety from object-level safety; avoid mutating shared objects concurrently.

## `sources/security/openssl/doc/man7/openssl_user_macros.pod.in`
- **Purpose:** Defines user macros that gate API exposure/deprecation visibility.
- **Important symbols/config:** `OPENSSL_API_COMPAT` (hex legacy or decimal `mmnnpp` form), `OPENSSL_NO_DEPRECATED`, `OPENSSL_ENGINE_STUBS`; must be defined before dependent headers.
- **Dependencies:** Header preprocessing, generated default from build config template substitution.
- **Integration role:** Compile-time compatibility/migration control across API eras (notably 1.x→3.x→4.x transitions).
- **Risks:** Late macro definition has no effect; `ENGINE` stubs only emulate failure (no functional restore); version-form confusion can hide/ expose wrong symbols.
- **Study notes:** Standardize macro policy project-wide in compiler flags to avoid TU inconsistencies.

## `sources/security/openssl/doc/man7/ossl-guide-introduction.pod`
- **Purpose:** Top-level OpenSSL guide entry page (what OpenSSL is, install sources, guide map).
- **Important symbols/config:** Pointers to source/binaries/install docs and full guide sequence.
- **Dependencies:** `INSTALL.md`, platform `NOTES*`, downstream guide pages.
- **Integration role:** Onboarding/navigation document.
- **Risks:** Operational warning not to replace OS-packaged OpenSSL in-place.
- **Study notes:** Use as curriculum index; not API-semantic reference.

## `sources/security/openssl/doc/man7/ossl-guide-libcrypto-introduction.pod`
- **Purpose:** Intro to `libcrypto`, especially provider-era algorithm fetching and EVP usage pattern.
- **Important symbols/config:** Explicit fetch APIs (`EVP_MD_fetch`, `EVP_CIPHER_fetch`, `EVP_KDF_fetch`, etc.), property queries, implicit-fetch behavior, context/init/update/final EVP flow.
- **Dependencies:** Providers, `OSSL_LIB_CTX`, properties subsystem, EVP families, encoder/decoder APIs.
- **Integration role:** Migration bridge from pre-3.0 “static algorithm object” style to explicit provider-backed fetching.
- **Risks:** Implicit fetch can be slower/less controlled; provider loading/context mistakes can select unexpected implementations.
- **Study notes:** Reuse explicitly fetched algorithm objects for hot paths; align property policy with security/compliance goals (e.g., FIPS).

## `sources/security/openssl/doc/man7/ossl-guide-libraries-introduction.pod`
- **Purpose:** Intro to `libcrypto` + `libssl`, providers, library contexts, properties, threading, error handling.
- **Important symbols/config:** `OSSL_LIB_CTX`, provider loading strategy, default vs base/FIPS/legacy/null providers, default properties APIs, get0/get1/set0/set1 conventions.
- **Dependencies:** Broadly all major OpenSSL subsystems and config file loading.
- **Integration role:** Architectural map for application-level OpenSSL integration decisions.
- **Risks:** Implicit default-provider behavior can surprise multi-provider setups; modifying factory objects post-derivation is unsafe.
- **Study notes:** Decide provider/context model early; load providers once at startup; check all return values and error stack.

## `sources/security/openssl/doc/man7/ossl-guide-libssl-introduction.pod`
- **Purpose:** Intro to `libssl` object model across TLS/DTLS/QUIC.
- **Important symbols/config:** Core structures `SSL_CTX`, `SSL`, `SSL_METHOD`, `SSL_SESSION`, `SSL_CIPHER`; protocol/stream model differences.
- **Dependencies:** Depends on `libcrypto`; links to TLS/QUIC guide pages.
- **Integration role:** Conceptual baseline before protocol-specific implementation work.
- **Risks:** Notes QUIC support “client side only” here, which can conflict with newer server/listener docs elsewhere; version-sensitive interpretation needed.
- **Study notes:** Keep clear separation between connection objects and stream objects, especially for QUIC multi-stream designs.

