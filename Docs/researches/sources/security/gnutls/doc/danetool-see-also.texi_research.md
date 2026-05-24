# Research: sources/security/gnutls/doc/danetool-see-also.texi

Source group: `group-026524-380eedcc0339`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/doc/cha-crypto.texi`
- **Purpose:** User-facing chapter for using GnuTLS as a crypto helper API (not a primitive-level crypto library).
- **Important symbols/config:** AEAD vs legacy cipher APIs (`gnutls_aead_cipher_*`, `gnutls_cipher_*`), abstract key APIs (`gnutls_privkey_*`, `gnutls_pubkey_*`), PKCS7/CMS, HPKE (`gnutls_hpke_*`), hash/HMAC (`gnutls_hash_*`, `gnutls_hmac_*`), RNG (`gnutls_rnd`), crypto override registration (`gnutls_crypto_register_*`).
- **Dependencies:** Relies on backend abstraction; explicitly points to nettle for lower-level primitives.
- **Integration role:** Bridges protocol-layer users to selected crypto operations and extension points without exposing raw primitive internals.
- **Risks/study notes:** Strong guidance toward AEAD APIs to reduce misuse; legacy APIs inherit backend constraints and are easier to misuse.

## `sources/security/gnutls/doc/cha-errors.texi`
- **Purpose:** Appendix entry point for library-wide error semantics.
- **Important symbols/config:** `GNUTLS_E_SUCCESS == 0`; includes generated `error_codes.texi`.
- **Dependencies:** Depends on generated error-code table content.
- **Integration role:** Central canonical reference for negative return values used throughout docs.
- **Risks/study notes:** Consumers should code for `< 0` failure checks, not equality-only success checks.

## `sources/security/gnutls/doc/cha-features.texi`
- **Purpose:** Additional-features appendix (currently kTLS focus).
- **Important symbols/config:** Kernel module commands (`modprobe tls`, `kldload tls`), rekey support note (`Linux v6.14`), cross-ref to kTLS enablement section.
- **Dependencies:** OS kernel capabilities (Linux/FreeBSD).
- **Integration role:** Operational deployment guidance beyond pure API usage.
- **Risks/study notes:** Version-sensitive kernel behavior; FreeBSD gap on rekey support noted.

## `sources/security/gnutls/doc/cha-functions.texi`
- **Purpose:** API reference index/chapter scaffold by subsystem.
- **Important symbols/config:** Includes per-API texi fragments (`gnutls-api.texi`, `x509-api.texi`, `crypto-api.texi`, etc.); header ownership mapping (`gnutls/*.h`).
- **Dependencies:** Generated/maintained include fragments and installed headers; `libgnutls-dane` for DANE API.
- **Integration role:** Top-level navigation map connecting conceptual chapters to exact APIs.
- **Risks/study notes:** “Compatibility API” explicitly marked potentially removable; historic function placement split across core/crypto sections.

## `sources/security/gnutls/doc/cha-gtls-app.texi`
- **Purpose:** Main application integration guide for TLS/DTLS lifecycle and operational patterns.
- **Important symbols/config:** Session init/flags (`gnutls_init`, `GNUTLS_NONBLOCK`, early-data/false-start/post-handshake flags), credential association APIs, transport callbacks, priority strings, resumption, anti-replay, renegotiation/reauth, key-size policy APIs.
- **Dependencies:** System sockets/polling semantics, trust store setup, optional PKCS#11/OCSP/DANE components, version-dependent behavior notes.
- **Integration role:** End-to-end implementation playbook from init to shutdown, including advanced production topics.
- **Risks/study notes:** Many security-sensitive toggles (`%COMPAT`, unsafe renegotiation, early data replay risk, weak protocols/algorithms); heavy version caveats require strict API-version awareness.

## `sources/security/gnutls/doc/cha-gtls-examples.texi`
- **Purpose:** Curated catalog of example programs and where to find them.
- **Important symbols/config:** `@verbatiminclude` hooks to `examples/*.c`/`*.cpp`; anchors for key scenarios (X.509, DTLS, PKCS#11, resume, TOFU, PSK/SRP, OCSP).
- **Dependencies:** Example source files in `doc/examples` and helper modules (`tcp.c`, `udp.c`).
- **Integration role:** Practical companion to conceptual/API chapters.
- **Risks/study notes:** Explicitly says examples are simplified and lightly checked for errors; not production-hardened by default.

## `sources/security/gnutls/doc/cha-internals.texi`
- **Purpose:** Developer-oriented internal architecture overview.
- **Important symbols/config:** Handshake state-machine model, auth module interface (`mod_auth_st`), extension interfaces (`gnutls_ext_recv_func`, `gnutls_ext_send_func`), extension registration workflow, RNG internals, FIPS mode behavior/APIs.
- **Dependencies:** Internal source areas (`auth/*`, `lib/ext/*`, `hello_ext.c`, `gnutls_int.h`), backend libraries and system RNG.
- **Integration role:** Explains where and how to extend internals (auth methods/extensions) and how crypto backend layering works.
- **Risks/study notes:** Internal API/structures are less stable than public APIs; FIPS strict/lax mode transitions are high-impact and must be carefully scoped.

## `sources/security/gnutls/doc/cha-intro-tls.texi`
- **Purpose:** Protocol-level primer for TLS/DTLS concepts and extension ecosystem.
- **Important symbols/config:** Record/alert/handshake layering, cipher/MAC tables, alert semantics, extension APIs (SNI, tickets, heartbeat, SRTP, ALPN, false start, safe renegotiation).
- **Dependencies:** RFC references and cross-links to implementation chapters.
- **Integration role:** Conceptual foundation for application/security design choices.
- **Risks/study notes:** Contains legacy compatibility discussion (SSL3, weak ciphers, renegotiation pitfalls); highlights tradeoffs between interop and security posture.

## `sources/security/gnutls/doc/cha-library.texi`
- **Purpose:** High-level introduction to GnuTLS capabilities, components, and installation/configuration.
- **Important symbols/config:** Protocol support matrix, dependency list (nettle/gmp/libtasn1 optional libs), configure flags for feature toggles and trust-store defaults.
- **Dependencies:** Build ecosystem (`configure`, `pkg-config`, optional libs like p11-kit/tpm/zlib/libidn).
- **Integration role:** Entry point for adopters and packagers, especially distro-level defaults.
- **Risks/study notes:** Build-time feature disabling can reduce capability/interoperability; trust-store configuration choices are policy-critical.

## `sources/security/gnutls/doc/cha-preface.texi`
- **Purpose:** Manual scope, security caveat, and assumed reader knowledge.
- **Important symbols/config:** Emphasizes GnuTLS is only one component of system security.
- **Dependencies:** References external foundational literature.
- **Integration role:** Sets expectations for the rest of documentation.
- **Risks/study notes:** Explicit warning against “false sense of security” if API is used incorrectly.

## `sources/security/gnutls/doc/cha-programs.texi`
- **Purpose:** Chapter wrapper for bundled command-line tools.
- **Important symbols/config:** Includes tool invocation chapters for `gnutls-cli`, `gnutls-serv`, `gnutls-cli-debug`.
- **Dependencies:** Separate `invoke-*.texi` files.
- **Integration role:** Operational/testing interface to library behavior without custom code.
- **Risks/study notes:** This file is an index shell; substantive behavior is in included docs.

## `sources/security/gnutls/doc/cha-shared-key.texi`
- **Purpose:** Shared-key/password/anonymous auth methods outside certificate PKI.
- **Important symbols/config:** PSK modes (`PSK`, `DHE-PSK`, `ECDHE-PSK`, `RSA-PSK`), SRP methods, anonymous KX; helper APIs (`gnutls_key_generate`, SRP encode/decode helpers).
- **Dependencies:** RFC-defined PSK/SRP specs; includes `psktool` and `srptool` invocation docs.
- **Integration role:** Alternative auth mechanisms and their constraints.
- **Risks/study notes:** SRP/anonymous not TLS1.3; anonymous auth explicitly MITM-vulnerable and discouraged except narrow cases.

## `sources/security/gnutls/doc/cha-support.texi`
- **Purpose:** User/developer support channels, bug reporting, contribution, certification info.
- **Important symbols/config:** Mailing lists, bug report requirements, coding-style/process rules, FIPS certification pointer.
- **Dependencies:** Project governance infrastructure (lists, FSF copyright process).
- **Integration role:** Collaboration and maintenance workflow documentation.
- **Risks/study notes:** Poor bug reports are explicitly non-actionable; contribution acceptance depends on process compliance.

## `sources/security/gnutls/doc/cha-tokens.texi`
- **Purpose:** Abstract key APIs and hardware-backed key handling (PKCS#11/TPM/system/custom URLs).
- **Important symbols/config:** `gnutls_privkey_t`/`gnutls_pubkey_t` import ops, PKCS#11 init/manual provider loading, PIN callbacks, object listing/copy/deletion, custom URL registration, TPM URL/import/generation APIs.
- **Dependencies:** p11-kit + PKCS#11 modules, TPM stack (`tcsd`, TPM ownership), optional system key stores.
- **Integration role:** Security-hardening path for key isolation and non-exportable operations.
- **Risks/study notes:** Fork + PKCS#11 complexity, TPM API limited to TPM 1.2 and discouraged versus PKCS#11 wrappers, PIN callback design is security-sensitive.

## `sources/security/gnutls/doc/cha-upgrade.texi`
- **Purpose:** Version-to-version migration exceptions and deprecation/removal map.
- **Important symbols/config:** Replacement matrix across 2.12→3.6 lines; semantic changes (init behavior, TLS1.3 effects, removed APIs, priority-string changes).
- **Dependencies:** Historical API/version knowledge.
- **Integration role:** Compatibility guide for maintainers modernizing legacy code.
- **Risks/study notes:** Many “no replacement” removals and TLS1.3 behavior shifts can silently break assumptions if not audited.

## `sources/security/gnutls/doc/common.c`
- **Purpose:** Small escaping helpers used by documentation generators.
- **Important symbols/config:** `escape_string` (LaTeX-ish escaping for `_` and `#`), `escape_texi_string` (Texinfo underscore handling).
- **Dependencies:** Used by local doc tooling (e.g., `errcodes.c`).
- **Integration role:** Sanitizes generated text before emitting docs.
- **Risks/study notes:** Buffer-bound checks are simplistic (`j < buffer_size - 1`) while some replacements add multiple chars; potential truncation/edge overflow risk if near boundary due to multi-char expansions.

## `sources/security/gnutls/doc/common.h`
- **Purpose:** Prototypes for doc escaping helpers.
- **Important symbols/config:** Declares `escape_string`, `escape_texi_string`.
- **Dependencies:** Consumed by C generators in doc tooling.
- **Integration role:** Shared interface layer for small generator utilities.
- **Risks/study notes:** No explicit size type (`int` buffer_size), so caller discipline matters.

## `sources/security/gnutls/doc/danetool-examples.texi`
- **Purpose:** Command examples for generating/checking DANE TLSA records.
- **Important symbols/config:** `danetool --tlsa-rr`, `--check`, `--starttls-proto=smtp`, `--ca`, `--no-domain`.
- **Dependencies:** `danetool` utility and DNS/DNSSEC-aware workflows.
- **Integration role:** Hands-on DANE operational recipes.
- **Risks/study notes:** Correct flags materially change TLSA semantics (EE vs CA/domain usage); operator misunderstanding can publish wrong records.

## `sources/security/gnutls/doc/danetool-see-also.texi`
- **Purpose:** Minimal “see also” reference.
- **Important symbols/config:** Points to `certtool(1)`.
- **Dependencies:** Manpage ecosystem.
- **Integration role:** Cross-reference stub for related tooling.
- **Risks/study notes:** None beyond being intentionally minimal.

## `sources/security/gnutls/doc/doc.mk`
- **Purpose:** Build metadata listing headers and C sources used for documentation generation.
- **Important symbols/config:** `HEADER_FILES`, `C_SOURCE_FILES`, `C_X509_SOURCE_FILES`.
- **Dependencies:** Repository layout under `lib/`, `libdane/`, include paths.
- **Integration role:** Input inventory for doc extraction pipelines.
- **Risks/study notes:** Wildcard patterns can miss/misclassify moved files if tree layout changes; doc completeness depends on this list.

## `sources/security/gnutls/doc/epub.texi`
- **Purpose:** Master Texinfo document orchestrating full manual build.
- **Important symbols/config:** Global macros (`showfunc*`, `showenumdesc`, `funcref`), `@include` ordering of all chapters/appendices, indices/menu.
- **Dependencies:** All included chapter files and generated enum/function fragments.
- **Integration role:** Single assembly root for info/epub/manual outputs.
- **Risks/study notes:** Include order and macro behavior define final structure; broken include paths or macro misuse can invalidate large parts of output.

## `sources/security/gnutls/doc/errcodes.c`
- **Purpose:** Generator that emits error-code tables for Texinfo (default) or LaTeX mode.
- **Important symbols/config:** Iterates negative error space (`for i = 0; i > -MAX_CODES; i--`), uses `gnutls_strerror_name`/`gnutls_strerror`, mode switch on `argc`, `MAX_CODES=600`.
- **Dependencies:** Linked GnuTLS runtime and `common.{c,h}` escape helpers.
- **Integration role:** Produces content consumed by error-code documentation.
- **Risks/study notes:** `strcpy` into fixed 128-byte name field can overflow if unexpected long names; sorting scaffold exists (`compar`, `qsort`) but is disabled in LaTeX path, so order is discovery order rather than lexical.

