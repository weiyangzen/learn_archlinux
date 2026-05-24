# Research: sources/security/openssl/apps/ca-cert.srl

Source group: `group-026791-e2ad01eafec9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/apps/CA.pl.in`
- **Purpose:** Perl wrapper around `openssl` subcommands (`req`, `ca`, `x509`, `verify`, `pkcs12`) to simplify common mini-CA workflows (`-newca`, `-sign`, `-revoke`, `-crl`, etc.).
- **Important symbols/config:** `@OPENSSL_CMDS`, `parse_extra()` for `-extra-<cmd>` argument injection, default paths (`CATOP=./demoCA`, `cakey.pem`, `cacert.pem`), and env overrides (`OPENSSL`, `OPENSSL_CONFIG`).
- **Dependencies:** External `openssl` executable; shell/Windows quoting logic in `split_val()` and `split_val_win32()`; filesystem layout under `demoCA`.
- **Integration role:** Installed as script `CA.pl` (from `build.info`) for operator-facing CA orchestration on top of `apps/ca.c`.
- **Risks:** Shell-like parsing complexity (quoting/escaping edge cases), interactive prompts in `-newca`, weak defaults if users run with old configs/keys, and misuse of `-extra-*` can alter security-sensitive command behavior.
- **Study notes:** Good map of intended human workflow around `openssl ca`; compare each mode with direct `ca` CLI behavior to understand abstraction gaps.

## FILE: `sources/security/openssl/apps/asn1parse.c`
- **Purpose:** Implements `openssl asn1parse` command: read/generate ASN.1, parse/dump structure, optionally extract DER slices and decode known ASN.1 items.
- **Important symbols/config:** `asn1parse_options`, `asn1parse_main()`, `do_generate()`, options like `-inform`, `-offset`, `-length`, repeated `-strparse`, `-item`, `-dump/-dlimit`.
- **Dependencies:** OpenSSL app framework (`apps.h`, `progs.h`), BIO I/O, PEM/DER/B64 handling, ASN.1 core (`ASN1_parse_dump`, `ASN1_ITEM_lookup`, `ASN1_generate_nconf`).
- **Integration role:** One command module in unified `openssl` binary; used for debugging/inspection and low-level ASN.1 experimentation.
- **Risks:** Large/hostile ASN.1 input can stress memory/parse paths; offset/length misuse can mislead analysis; `-item` relies on correct type selection.
- **Study notes:** Focus on input path split (PEM read vs base64 BIO vs generated ASN.1) and the `-strparse` iterative “dig into nested blob” logic.

## FILE: `sources/security/openssl/apps/build.info`
- **Purpose:** Build recipe for `apps/` target(s), especially the `openssl` program and generated command dispatch sources.
- **Important symbols/config:** `$OPENSSLSRC` command source list, feature-gated additions (`ec`, `ocsp`, `ts`, `rsa`, `cms`, `cmp`, etc.), `GENERATE[progs.c/progs.h]=progs.pl`, `SCRIPTS{misc}=CA.pl`.
- **Dependencies:** OpenSSL build system templating (`IF[...]`), `../configdata.pm`, platform conditionals (Windows resource, VMS/Cygwin/mingw/VC).
- **Integration role:** Determines which app commands compile and which scripts install; links `openssl` against `libapps.a` and `../libssl`.
- **Risks:** Feature toggle combinations can silently change CLI surface; generation ordering mistakes can break dispatch table consistency.
- **Study notes:** Central index for command-module coverage; use it first when mapping which `apps/*.c` files are active per build config.

## FILE: `sources/security/openssl/apps/ca-cert.srl`
- **Purpose:** Serial number state file used by CA tooling.
- **Important symbols/config:** Contains `07` (hex-style serial progression artifact).
- **Dependencies:** Consumed by CA serial load/rotate helpers in `ca.c` workflows.
- **Integration role:** Persistent issuance state for deterministic serial allocation when not using random serial mode.
- **Risks:** Manual edits/corruption can cause duplicate serial issuance or DB mismatch.
- **Study notes:** Pair analysis with `serial`/`index.txt` handling in `ca.c` (`load_serial`, `save_serial`, `rotate_serial`).

## FILE: `sources/security/openssl/apps/ca-key.pem`
- **Purpose:** PEM private key fixture (unencrypted PKCS#8 `BEGIN PRIVATE KEY`).
- **Important symbols/config:** RSA private key material embedded directly in repo content.
- **Dependencies:** Used by CA request/cert fixtures and likely local demo/test signing flows.
- **Integration role:** Provides CA signing key for sample/demo CA operations.
- **Risks:** Plaintext private key in tree is high sensitivity outside test-only contexts; accidental reuse in real deployments would be critical.
- **Study notes:** Treat as non-production fixture; verify fixture scope and ensure no packaging/deployment path ships it.

## FILE: `sources/security/openssl/apps/ca-req.pem`
- **Purpose:** PEM CSR fixture (`BEGIN CERTIFICATE REQUEST`) for CA setup/testing.
- **Important symbols/config:** Subject fields include `Test CA (1024 bit)`; public key corresponds to fixture key material.
- **Dependencies:** Consumed by CA issuance paths (`CA.pl -newca` / `ca` command flows).
- **Integration role:** Seed input for generating/signing CA cert in demo scenarios.
- **Risks:** Legacy key size indication (1024-bit) reflects weak modern security posture if misused beyond tests.
- **Study notes:** Useful for tracing CSR-to-cert path in `certify()` and policy enforcement in `do_body()`.

## FILE: `sources/security/openssl/apps/ca.c`
- **Purpose:** Core implementation of `openssl ca`: certificate issuance, policy enforcement, database management, revocation, and CRL generation.
- **Important symbols/config:** `ca_options`, `ca_main()`, `certify()/certify_cert()/certify_spkac()`, `do_body()`, `do_revoke()`, `do_updatedb()`, `make_revocation_str()/make_revoked()/unpack_revinfo()`, config keys like `default_ca`, `database`, `serial`, `private_key`, `policy`, `x509_extensions`, `crl_extensions`.
- **Dependencies:** OpenSSL X509/ASN1/EVP/CONF/TXT_DB/OCSP APIs; app utility layer (`load_key`, `load_cert_pass`, `opt_*`, `do_EXT_add_nconf`, serial/index rotate helpers).
- **Integration role:** Backend for CA.pl wrapper and direct `openssl ca` CLI usage; authoritative state transition point for cert DB and CRL artifacts.
- **Risks:** Complex mutable state (index/serial/crlnumber rotation), policy misconfiguration hazards, extension-copy pitfalls, interactive commit path, and revocation metadata parsing edge cases.
- **Study notes:** Study in phases: option/config resolution → key/cert/db loading → issuance pipeline (`do_body`) → persistence/rotation → CRL/revoke paths; this file is central to OpenSSL’s file-based CA model.

## FILE: `sources/security/openssl/apps/cert.pem`
- **Purpose:** PEM certificate fixture.
- **Important symbols/config:** Encoded cert appears to have historical validity window (1997 dates visible in PEM text block metadata lines when decoded).
- **Dependencies:** Likely used by app examples/tests (not executable code).
- **Integration role:** Static input for certificate parsing/verification demonstrations.
- **Risks:** Expired/legacy certificate characteristics can confuse users if mistaken for current trust material.
- **Study notes:** Treat as historical test vector; check which tests/scripts reference it before changing/removing.

## FILE: `sources/security/openssl/apps/ciphers.c`
- **Purpose:** Implements `openssl ciphers` command for listing/filtering cipher suites and converting standard names.
- **Important symbols/config:** `ciphers_options`, `ciphers_main()`, protocol version filters (`-tls1`…`-tls1_3`), `-s` supported-only mode, `-stdname`, `-convert`, optional `-ciphersuites` for TLS 1.3.
- **Dependencies:** SSL API (`SSL_CTX`, `SSL`, cipher stack accessors), provider option plumbing, optional PSK/SRP hooks.
- **Integration role:** Diagnostic/operational CLI for cipher selection visibility and policy debugging.
- **Risks:** Output interpretation depends on build features/providers/protocol min-max settings; users may misread “available” vs “enabled in deployment”.
- **Study notes:** Distinguish `SSL_get_ciphers()` vs `SSL_get1_supported_ciphers()` semantics and how protocol bounds affect result sets.

## FILE: `sources/security/openssl/apps/client.pem`
- **Purpose:** Combined test client certificate plus RSA private key fixture.
- **Important symbols/config:** Includes human-readable subject/issuer header lines, PEM cert, and `BEGIN RSA PRIVATE KEY` block in same file.
- **Dependencies:** Consumable by OpenSSL apps expecting client cert/key material for handshake tests.
- **Integration role:** Test/demo credential bundle for TLS client-auth scenarios.
- **Risks:** Plaintext private key in repo; certificate validity window in file suggests expired historical test material; unsafe if reused operationally.
- **Study notes:** Useful for end-to-end app command exercises (`s_client`/`s_server`) but should be isolated to non-production test flows.

