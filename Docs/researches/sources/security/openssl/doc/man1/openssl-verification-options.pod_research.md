# Research: sources/security/openssl/doc/man1/openssl-verification-options.pod

Source group: `group-026985-102c3db116f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/doc/man1/openssl-s_time.pod.in`
- **Purpose:** Documents `openssl s_time`, a TLS client benchmark for connection-rate and optional payload transfer timing.
- **Important symbols/config:** Core flags: `-connect`, `-www`, `-new`/`-reuse`, `-time`, protocol selectors (`-tls1_*`), cipher selection (`-cipher`, `-ciphersuites`), trust/provider macro-inserted options, `SSL_CIPHER` env fallback.
- **Dependencies:** Cross-references `openssl(1)`, `openssl-ciphers(1)`, `openssl-s_client(1)`; relies on generic trust/provider option blocks (`$OpenSSL::safe::*`).
- **Integration role:** CLI-performance doc aligned with OpenSSL’s shared TLS option model and verification option set.
- **Risks:** `-verify` explicitly does not fail handshake on verify errors (diagnostic behavior can be misread as secure validation); protocol toggles are limited vs `s_client`.
- **Study notes:** Clarifies default behavior when neither `-new` nor `-reuse` is passed (runs both), and deprecates lowercase `-cafile` alias since 3.0.

### `sources/security/openssl/doc/man1/openssl-sess_id.pod`
- **Purpose:** Documents `openssl sess_id` for decoding/printing/re-encoding serialized TLS session objects.
- **Important symbols/config:** `-inform/-outform` (`DER|PEM|NSS`), `-text`, `-cert`, `-context`, `-noout`.
- **Dependencies:** References `openssl-format-options(1)` and TLS/cipher docs.
- **Integration role:** Diagnostic bridge for session artifacts, including NSS keylog export format.
- **Risks:** Exposes `Master-Key` in output; high secrecy risk if used outside controlled debugging.
- **Study notes:** Explicitly states binary session format is version-variable and undocumented.

### `sources/security/openssl/doc/man1/openssl-skeyutl.pod.in`
- **Purpose:** Introduces `openssl skeyutl` for opaque symmetric key management (provider-backed, non-raw keys).
- **Important symbols/config:** `-cipher`, `-skeymgmt`, `-skeyopt opt:value`, `-genkey`, provider options.
- **Dependencies:** Depends on provider ecosystem and `EVP_SKEY(3)` concepts; discovery via `openssl list -skey-managers`.
- **Integration role:** New CLI surface for hardware/token-backed symmetric key objects where key bytes are not exportable.
- **Risks:** Option compatibility constraints (`-skeyopt` not combinable with raw-key-implying paths) can cause user confusion.
- **Study notes:** Added in OpenSSL 3.5; very new, likely evolving semantics.

### `sources/security/openssl/doc/man1/openssl-smime.pod.in`
- **Purpose:** Legacy S/MIME (PKCS#7-era) command doc for sign/encrypt/decrypt/verify/resign operations.
- **Important symbols/config:** Mutually exclusive mode flags (`-encrypt/-decrypt/-sign/-resign/-verify/-pk7out`), format controls, signer/recipient/key material options, verification/trust/provider/config option macros, streaming flags (`-stream/-indef`).
- **Dependencies:** Interacts with certificate verification stack, MIME handling, cipher selection, passphrase format docs.
- **Integration role:** Backward-compatible mail security command; explicitly points newer workflows to CMS tool.
- **Risks:** No signer revocation checking; parser limitations; only S/MIME v2 focus; operational pitfalls with MIME formatting and detached content handling.
- **Study notes:** Default encryption changed to AES-256 in 3.5; engine removed in 4.0; exit-code mapping is well-defined for automation.

### `sources/security/openssl/doc/man1/openssl-speed.pod.in`
- **Purpose:** Benchmark harness for crypto algorithm throughput/ops.
- **Important symbols/config:** `-evp`, `-hmac`, `-cmac`, `-aead`, `-mb`, `-multi`, `-async_jobs`, `-seconds`, `-bytes`, `-kem-algorithms`, `-signature-algorithms`, `-testmode`.
- **Dependencies:** Provider/runtime algorithm availability; OpenSSL config loading; optional memory lock/runtime knobs.
- **Integration role:** Primary CLI performance regression and capability measurement tool.
- **Risks:** Mixed benchmark modes can produce misleading apples-to-oranges numbers; precompiled algorithm subset limitation for positional `algorithm`.
- **Study notes:** `-testmode` (3.4) is useful for CI sanity checks (functional pass/fail, not performance characterization).

### `sources/security/openssl/doc/man1/openssl-spkac.pod.in`
- **Purpose:** Handles Netscape SPKAC generation/inspection/signature verification.
- **Important symbols/config:** `-key`, `-challenge`, `-verify`, `-spkac`, `-spksect`, `-pubkey`, `-digest` (default MD5).
- **Dependencies:** Uses key loading and passphrase infrastructure; provider option block included.
- **Integration role:** Niche interoperability path for historical browser/keygen enrollment formats.
- **Risks:** Legacy workflow and MD5 default may be weak for modern expectations; replay concerns if challenge handling is poor.
- **Study notes:** Useful for converting SPKAC flows into CA processing (`openssl-ca`), but primarily legacy maintenance.

### `sources/security/openssl/doc/man1/openssl-srp.pod.in`
- **Purpose:** Deprecated tool for SRP verifier file maintenance.
- **Important symbols/config:** Mode flags `-add/-modify/-delete/-list` (mutually constrained), `-srpvfile`, `-gn` (RFC5054 groups), `-userinfo`, config/provider/random option macros.
- **Dependencies:** Relies on OpenSSL config and passphrase input conventions.
- **Integration role:** Administrative utility for older SRP auth deployments.
- **Risks:** Deprecated status implies long-term removal/limited support; security posture depends on legacy SRP file handling practices.
- **Study notes:** Includes a duplicated macro token near end (`opt_r_synopsis`) likely from templating; verify generated manpage correctness.

### `sources/security/openssl/doc/man1/openssl-storeutl.pod.in`
- **Purpose:** Generic STORE URI fetch/list/display utility for certs/keys/CRLs/symmetric keys.
- **Important symbols/config:** Selectors `-certs/-keys/-crls/-skeys`, recursive fetch `-r`, search filters (`-subject`, `-issuer`+`-serial`, `-alias`, `-fingerprint`, digest selector), output/text flags.
- **Dependencies:** OSSL_STORE loaders and URI schemes; provider system.
- **Integration role:** Common introspection and extraction endpoint across file/store backends.
- **Risks:** Output file overwrite is non-atomic and truncates first; option ordering requirement before `uri` can trip scripts.
- **Study notes:** `-skeys` added in 4.0, aligning with broader symmetric-key object support.

### `sources/security/openssl/doc/man1/openssl-ts.pod.in`
- **Purpose:** RFC3161 timestamping client/server/verification command set.
- **Important symbols/config:** Three modes `-query/-reply/-verify`; TSA config section controls (`tsa`, `default_tsa`, `serial`, `signer_*`, policies, digest allowlist, ESS options), trust/provider verification options.
- **Dependencies:** Heavy dependency on config file for `-reply`; certificate validation options for `-verify`; references `tsget` for HTTP transport.
- **Integration role:** Core timestamp token lifecycle manager inside CLI suite.
- **Risks:** Manual transport requirement in this command (no direct HTTP send); serial file locking race noted; strict TSA cert EKU requirements can cause deployment errors.
- **Study notes:** Good source for mapping TSA policy and certificate constraints; includes strong operational examples.

### `sources/security/openssl/doc/man1/openssl-verification-options.pod`
- **Purpose:** Canonical reference for shared X.509 verification semantics/options used across commands.
- **Important symbols/config:** Trust source options (`-CAfile/-CApath/-CAstore/-trusted/-untrusted`), policy/time/security flags (`-purpose`, `-verify_name`, `-auth_level`, `-partial_chain`, `-x509_strict`, CRL flags), identity checks.
- **Dependencies:** Defines behavior around `X509_verify_cert(3)` and related APIs; linked by many command manpages.
- **Integration role:** Central contract for consistent certificate path building and validation behavior in OpenSSL CLI/apps.
- **Risks:** Non-backtracking issuer selection and trust-store search order can yield surprising validation outcomes; nuanced EKU-on-CA behavior differs from strict RFC mental models.
- **Study notes:** Critical for understanding command-specific verification results; includes explicit policy/purpose matrix and duplicate-extension rejection rule.

### `sources/security/openssl/doc/man1/openssl-verify.pod.in`
- **Purpose:** Dedicated certificate chain verification command doc.
- **Important symbols/config:** `-trusted`, `-untrusted`, `-CRLfile`, `-crl_download`, `-show_chain`, `-vfyopt`, plus shared name/trust/verification/provider macros.
- **Dependencies:** Delegates semantics to `openssl-verification-options(1)` and X509 error code docs.
- **Integration role:** Practical front-end for validating leaf certs/chains and debugging path issues.
- **Risks:** Option parsing caveat: first non-flag ends option parsing; late flags become cert inputs silently.
- **Study notes:** Emphasizes multi-error reporting behavior (diagnostic-focused rather than fail-fast).

### `sources/security/openssl/doc/man1/openssl-version.pod`
- **Purpose:** Documents version/build-information introspection command.
- **Important symbols/config:** `-a` aggregate, targeted flags (`-v/-b/-o/-f/-p/-d/-m/-r/-c/-w`).
- **Dependencies:** Reflects build-time macros and platform-specific metadata.
- **Integration role:** Baseline environment fingerprinting for support/bug reports and scripting.
- **Risks:** `-w` is Windows-only; scripts should handle absent output cross-platform.
- **Study notes:** History explains `OSSL_WINCTX` rationale and Windows registry-based directory indirection post-3.4 limitation fix.

### `sources/security/openssl/doc/man1/openssl-x509.pod.in`
- **Purpose:** High-surface command for cert display, transformation, creation, signing (self/micro-CA), trust-attribute editing.
- **Important symbols/config:** Major mode switches (`-new`, `-req`, `-x509toreq`, `-CA`), extension handling (`-copy_extensions`, `-extfile`, `-extensions`, `-clrext`), checks (`-checkhost/-checkemail/-checkip/-checkend`), trust attribute controls (`-addtrust/-addreject`), signing/hash options.
- **Dependencies:** Integrates with config parser, extension framework, verification semantics, passphrase/provider options.
- **Integration role:** Central Swiss-army command for X.509 lifecycle tasks and trust metadata manipulation.
- **Risks:** Easy to produce invalid or insecure cert artifacts with inconsistent options; extension-copy behavior requires care to avoid unintended carryover.
- **Study notes:** OpenSSL 4.0 shifted extension sourcing toward config-driven model; 3.2 defaulted generated certs to v3 with key identifiers.

### `sources/security/openssl/doc/man1/openssl.pod`
- **Purpose:** Top-level manual for `openssl` CLI, command taxonomy, common options, and ecosystem links.
- **Important symbols/config:** Command summary, `no-XXX` availability check semantics, global option families (format/passphrase/random/verification/name/TLS/provider), env var pointers.
- **Dependencies:** References nearly all subcommand docs and shared manual pages (`config(5)`, `provider(7)`, etc.).
- **Integration role:** Entry-point map and behavioral contract for all command-line utilities.
- **Risks:** Some documented command lists include legacy/superseded tooling; users may miss newer preferred commands without reading notes.
- **Study notes:** Important historical transitions: interactive mode removed in 3.0, engine removed in 4.0, provider model emphasized.

### `sources/security/openssl/doc/man1/tsget.pod`
- **Purpose:** HTTP/HTTPS timestamp request transport client (send TSQ, save TSR).
- **Important symbols/config:** Server URL `-h`, output controls `-o/-e`, HTTPS mutual-auth knobs (`-k/-c/-p`), trust inputs (`-C/-P`), random options (`-r/-g`), `TSGET` env defaults.
- **Dependencies:** Delegates request creation/verification to `openssl ts`; uses Perl `WWW::Curl::Easy`.
- **Integration role:** Network transport companion for RFC3161 flows where `openssl ts` handles crypto/content.
- **Risks:** Writes raw response without semantic checks; trust options mandatory for HTTPS correctness; environment-sourced args (`TSGET`) can hide execution differences.
- **Study notes:** Supports connection reuse across multiple request files, useful for batch timestamping workflows.

