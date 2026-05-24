# Research: sources/security/openssl/doc/HOWTO/documenting-functions-and-macros.md

Source group: `group-026969-039de8619937`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/doc/HOWTO/adding-functions.md`

- **Purpose**: Maintainer workflow for adding new source files and new public APIs to OpenSSL with correct build/export bookkeeping.
- **Important symbols/config**:
  - `build.info` `SOURCE[...]` entries map C files to `libcrypto` or `libssl`.
  - Relative library paths vary by directory depth (e.g., `../libcrypto`, `../../libssl`).
  - Public headers must be under `include/openssl`.
  - `Configurations/unix-Makefile.tmpl` `@sslheaders_tmpl` is required when new public headers belong to `libssl`.
  - Export tracking files: `util/libcrypto.num`, `util/libssl.num`.
- **Dependencies**:
  - Build/update flow: `./Configure --strict-warnings [opts]`, `make update`, optionally `make doc-nits`.
  - References: `doc/internal/man7/build.info.pod`, `CONTRIBUTING.md`, documenting HOWTO.
- **Integration role**: Connects code addition to OpenSSL’s build graph, symbol export tables, OID/error generated files, and contribution hygiene.
- **Risks**:
  - Wrong `SOURCE[...]` relative path silently miswires builds.
  - Missing header placement or `@sslheaders_tmpl` edit causes API visibility/library mismatch.
  - Skipping `make update` leaves `.num` files stale; runtime/export issues likely.
  - Generated-file merge conflicts are common; guidance suggests separate commit for easier regeneration.
- **Study notes**:
  - Treat this as the canonical “plumbing checklist” before PR.
  - Pair with documentation HOWTO to avoid doc-policy failures after API additions.

## `sources/security/openssl/doc/HOWTO/certificates.txt`

- **Purpose**: Draft end-user HOWTO for generating cert requests, self-signed test certs, and handling returned cert/key formats.
- **Important symbols/config**:
  - Uses default `openssl.cnf` unless overridden via `-config`.
  - Key steps:
    - CSR: `openssl req -new -key privkey.pem -out cert.csr`
    - Self-signed test cert: `openssl req -new -x509 -key privkey.pem -out cacert.pem -days 1095`
  - Mentions format handling via `-outform` and later conversion/packaging.
- **Dependencies**:
  - Relies on prior private-key generation (points to `keys.txt`).
  - External CA workflow/policy and OpenSSL manpages (`openssl-ca`, `config`).
- **Integration role**: Bridges key generation and application deployment by describing the CSR→CA→certificate path and basic self-signed path.
- **Risks**:
  - Marked `<DRAFT!>`; contains placeholders (`<formats.txt?>`) and older algorithm examples (includes DSA flow).
  - Ambiguous phrasing around “raw DER thing in PEM format”; could confuse encoding/container distinctions.
  - Operationally light on SAN/modern profile requirements for real-world TLS cert issuance.
- **Study notes**:
  - Good conceptual intro, but verify with current manpages before operational use.
  - Use as historical/how-it-fits doc, not strict production runbook.

## `sources/security/openssl/doc/HOWTO/documenting-functions-and-macros.md`

- **Purpose**: Procedure for satisfying OpenSSL public API documentation policy when adding functions/macros.
- **Important symbols/config**:
  - Policy enforcement via `make doc-nits` / `check-docs`.
  - New manpage file convention: `doc/man3/FUNCTION.pod` (first symbol name for grouped docs).
  - Update doc index with `make generate_doc_buildinfo` (edits `doc/build.info`).
  - Macro-publicness reconciliation in `util/other.syms`.
  - `make update` is required so new functions enter `util/libcrypto.num`/`util/libssl.num` before doc checks catch them.
  - HISTORY section/version-entry requirement (checked with `find-doc-nits -i`).
- **Dependencies**:
  - Perl tooling (`util/find-doc-nits`), generated symbol tables, Windows DLL export context for `.num` ordinals.
- **Integration role**: Connects API implementation, symbol export metadata, and manual-page publication into one compliance pipeline.
- **Risks**:
  - Easy false confidence: undocumented functions may not be flagged until after `make update`.
  - Misnamed `.pod` files or missing `other.syms` entries cause CI/doc failures.
  - Generated metadata churn suggests separate commit discipline to reduce merge pain.
- **Study notes**:
  - Core sequencing insight: **implement → `make update` → docs + buildinfo → `make doc-nits`**.
  - Functions and macros differ mainly in where they’re recorded, not in final doc expectations.

## `sources/security/openssl/doc/HOWTO/keys.txt`

- **Purpose**: Draft HOWTO for generating private keys across classic and modern algorithms in OpenSSL CLI.
- **Important symbols/config**:
  - RSA: `openssl genrsa -aes256 -out privkey.pem 2048`
  - EC: `openssl genpkey -algorithm EC -pkeyopt group:P-256 -aes256 -out private.key`
  - X25519: `openssl genpkey -algorithm X25519 -out xkey.pem`
  - Ed25519: `openssl genpkey -algorithm Ed25519 -out xkey.pem`
  - PQC:
    - ML-DSA: `ML-DSA-44/65/87`
    - ML-KEM: `ML-KEM-512/768/1024`
  - Notes purpose separation (ECDH/ECDSA/KEM should not share one key).
- **Dependencies**:
  - OpenSSL `genrsa`/`genpkey` command availability and algorithm support in build/provider config.
  - References to EVP manpages for PQC algorithms and demos under `demos/pkey`.
- **Integration role**: Foundational precursor for CSR/certificate workflows and for protocol-specific key usage.
- **Risks**:
  - Marked `<DRAFT!>`; may lag final wording/CLI guidance.
  - Some filename reuse in examples (`xkey.pem`, `key.pem`) can overwrite artifacts if followed blindly.
  - Security posture depends on password choice and deployment model (server startup automation vs key-at-rest protection).
- **Study notes**:
  - Useful quick matrix of algorithm-specific commands.
  - For production, pair with current manpages/provider docs to confirm algorithm availability and policy compliance.

