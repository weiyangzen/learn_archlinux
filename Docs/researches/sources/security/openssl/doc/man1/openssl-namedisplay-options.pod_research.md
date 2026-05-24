# Research: sources/security/openssl/doc/man1/openssl-namedisplay-options.pod

Source group: `group-026984-4cfa6b137287`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/doc/man1/openssl-genpkey.pod.in`
- **Purpose:** Canonical CLI for generating private keys or algorithm parameters across provider-backed key types.
- **Important symbols/config:** `-algorithm`, `-paramfile` (mutually exclusive), `-genparam`, repeated `-pkeyopt`, new `-encopt` (notably for ML-DSA/ML-KEM PKCS#8 encoding forms), provider/config include macros.
- **Dependencies:** `openssl list` outputs for discoverability, `openssl-passphrase-options(1)`, `EVP_PKEY-*` algorithm manpages.
- **Integration role:** Supersedes many algorithm-specific generators; central front door for classic + PQC keygen in OpenSSL CLI.
- **Risks:** Secret leakage via command-line `hexseed`; option-order constraints can cause subtle misuse; DH/DHX naming and type options can be confused.
- **Study notes:** Track 4.0 behavior changes (DER encryption handling, `-engine` removal) and 3.5+ PQC additions.

## `sources/security/openssl/doc/man1/openssl-genrsa.pod.in`
- **Purpose:** Legacy RSA-only private key generator.
- **Important symbols/config:** `numbits` positional last arg, `-F4/-3`, `-primes`, `-traditional`, cipher flags (`-aes256`, etc.).
- **Dependencies:** Passphrase options, provider/rand options, relation to `genpkey`.
- **Integration role:** Backward-compatible RSA workflow; narrower interface than `genpkey`.
- **Risks:** Users may prefer deprecated exponent `-3`; multi-prime keys can reduce interoperability.
- **Study notes:** Explicitly points users toward `openssl-genpkey(1)` for modern usage.

## `sources/security/openssl/doc/man1/openssl-info.pod`
- **Purpose:** Script-friendly output of single OpenSSL build/runtime info items.
- **Important symbols/config:** Single-choice flags like `-configdir`, `-modulesdir`, `-dsoext`, `-seeds`, `-windowscontext`.
- **Dependencies:** OpenSSL build-time defaults and platform-specific separators/context.
- **Integration role:** Lightweight plumbing command for scripts/tools needing deterministic environment metadata.
- **Risks:** One-item-per-run behavior can surprise wrappers; removed options across versions (`-enginesdir`).
- **Study notes:** Good anchor for automation portability checks.

## `sources/security/openssl/doc/man1/openssl-kdf.pod.in`
- **Purpose:** CLI wrapper for EVP KDF operations to derive key material.
- **Important symbols/config:** Required `-keylen`, `-kdfopt nm:v`, optional `-cipher/-digest/-mac`, KDF name positional.
- **Dependencies:** `EVP_KDF(3)` parameter model and algorithm-specific `EVP_KDF-*` docs.
- **Integration role:** User-space bridge from generic CLI to provider KDF implementations.
- **Risks:** Confusing text vs hex parameter forms; incorrect algorithm/parameter combinations fail hard.
- **Study notes:** Examples are comprehensive and act as practical parameter templates.

## `sources/security/openssl/doc/man1/openssl-list.pod.in`
- **Purpose:** Enumerates algorithms, providers, commands, groups, and feature state.
- **Important symbols/config:** `-all-algorithms`, many category switches, `-select`, `-verbose`, deprecated `-digest-commands/-cipher-commands`.
- **Dependencies:** Provider framework and build-time feature gating.
- **Integration role:** Discovery/introspection hub used by users and scripts before selecting algorithm names/options.
- **Risks:** Output shape varies by provider load and deprecation toggles; parser fragility in scripts.
- **Study notes:** “Display of algorithm names” section is key to understanding legacy vs provider naming.

## `sources/security/openssl/doc/man1/openssl-mac.pod.in`
- **Purpose:** Computes MACs over input data via EVP MAC implementations.
- **Important symbols/config:** `-macopt nm:v` (key/iv/custom/size/etc.), optional `-cipher/-digest`, `-binary`.
- **Dependencies:** `EVP_MAC(3)` + algorithm-specific docs (CMAC/GMAC/HMAC/KMAC/etc.).
- **Integration role:** Standardized MAC test/ops interface matching provider capabilities.
- **Risks:** Key material on CLI/environment can leak; `-digest` description text appears inconsistent/awkward and merits careful reading.
- **Study notes:** Includes command-line-only key source variants (`keyenv`, `keyfile`, `keystdin`) that are operationally important.

## `sources/security/openssl/doc/man1/openssl-namedisplay-options.pod`
- **Purpose:** Shared reference for DN/issuer/subject rendering controls across commands.
- **Important symbols/config:** Predefined styles (`RFC2253`, `oneline`, `multiline`), escaping flags, separators, naming modes (`sname/lname/oid`), `dn_rev`.
- **Dependencies:** ASN.1 string handling and command-level `-nameopt`.
- **Integration role:** Cross-command consistency layer for textual identity output.
- **Risks:** Mis-set escaping/format flags can break parser assumptions or produce misleading diagnostics.
- **Study notes:** Default composite option string is explicitly documented and useful for reproducing output.

## `sources/security/openssl/doc/man1/openssl-nseq.pod.in`
- **Purpose:** Converts between Netscape certificate sequence and PEM cert lists.
- **Important symbols/config:** `-toseq` switches direction; simple `-in/-out`.
- **Dependencies:** Legacy Netscape-specific cert sequence encoding.
- **Integration role:** Compatibility utility for old ecosystems.
- **Risks:** Obsolescent format with limited modern relevance; easy to misuse expecting PKCS#7/CMS behavior.
- **Study notes:** Minimal interface and examples; good candidate for deprecation awareness tracking.

## `sources/security/openssl/doc/man1/openssl-ocsp.pod.in`
- **Purpose:** Dual-mode OCSP client and mini-responder.
- **Important symbols/config:** Large option surface for request creation, transport (`-url/-host/-proxy`), verification controls, and responder state (`-index/-CA/-rsigner/-multi`).
- **Dependencies:** RFC 2560 model, cert path verification settings, CA index file format, HTTP transport.
- **Integration role:** Diagnostic and test harness for OCSP workflows in PKI pipelines.
- **Risks:** Dangerous debug flags (`-noverify`, `-no_signature_verify`, etc.); responder mode is explicitly not production-grade.
- **Study notes:** Verification section is critical for understanding trust decisions and “global responder” handling.

## `sources/security/openssl/doc/man1/openssl-passphrase-options.pod`
- **Purpose:** Shared spec for password source argument formats (`-passin/-passout` style).
- **Important symbols/config:** `pass:`, `env:`, `file:`, `fd:`, `stdin`.
- **Dependencies:** Platform behavior (`fd:` unsupported on Windows) and passphrase encoding rules.
- **Integration role:** Common contract referenced by many command manpages.
- **Risks:** CLI/env exposure of secrets; line-based reading semantics can surprise multi-password workflows.
- **Study notes:** Essential baseline doc for secure automation.

## `sources/security/openssl/doc/man1/openssl-passwd.pod.in`
- **Purpose:** Computes Unix-style password hashes for provided plaintext passwords.
- **Important symbols/config:** Algorithm switches (`-1`, `-apr1`, `-aixmd5`, `-5`, `-6`), `-salt`, batch input modes.
- **Dependencies:** BSD/Apache/AIX MD5 variants and SHA-crypt formats.
- **Integration role:** Compatibility tool for system/application password file generation.
- **Risks:** Deprecated/weak schemes still available; cleartext handling via CLI or table output.
- **Study notes:** Includes truncation warning controls and output formatting toggles useful for migration scripts.

## `sources/security/openssl/doc/man1/openssl-pkcs12.pod.in`
- **Purpose:** Parse and export PKCS#12/PFX bundles.
- **Important symbols/config:** Mode switch `-export`, import/export option split, `-legacy`, PBE/MAC controls (`-keypbe`, `-certpbe`, `-iter`, `-pbmac1_pbkdf2`, `-nomac`).
- **Dependencies:** PKCS#12 structures, provider availability (legacy ciphers), trust-store/chain building.
- **Integration role:** Main interoperability command for key+cert bundle exchange with browsers/JDK/Windows stacks.
- **Risks:** Legacy mode can weaken crypto defaults; interoperability flags (`-nomaciter`, weak PBE) reduce security.
- **Study notes:** Strongly version-sensitive behavior and defaults; history and notes sections matter.

## `sources/security/openssl/doc/man1/openssl-pkcs7.pod.in`
- **Purpose:** Processes PKCS#7 v1.5 objects and extracts certs/CRLs.
- **Important symbols/config:** `-print`, `-print_certs`, `-quiet`, `-text`, `-noout`, format switches.
- **Dependencies:** RFC 2315 PKCS#7 only; not CMS.
- **Integration role:** Legacy container inspection/conversion utility.
- **Risks:** Users may confuse with CMS support; output mode interactions (`-print_certs` + `-quiet`) affect downstream parsing.
- **Study notes:** Good for simple PEM/DER conversion and bundle extraction.

## `sources/security/openssl/doc/man1/openssl-pkcs8.pod.in`
- **Purpose:** Converts/encrypts/decrypts private keys in PKCS#8 forms.
- **Important symbols/config:** `-topk8`, `-nocrypt`, `-traditional`, `-v1/-v2/-v2prf`, `-scrypt*`, `-iter`, `-saltlen`.
- **Dependencies:** PKCS#5 v1.5/v2.0, PKCS#12 PBE algorithms, passphrase options.
- **Integration role:** Key format normalization and strengthening tool in key lifecycle operations.
- **Risks:** Legacy algorithm choices remain available for compatibility; same in/out file is non-atomic overwrite.
- **Study notes:** Defaults favor AES-256 + HMAC-SHA256 PBES2; compatibility caveats are explicitly documented.

## `sources/security/openssl/doc/man1/openssl-pkey.pod.in`
- **Purpose:** General key inspection/conversion command for public/private keys.
- **Important symbols/config:** `-check/-pubcheck`, `-pubin/-pubout`, `-text/_pub`, `-traditional`, `-encopt`, EC encoding knobs.
- **Dependencies:** Format options, passphrase options, provider key encoders (incl. ML-DSA/ML-KEM details).
- **Integration role:** General replacement for algorithm-specific key processing tools.
- **Risks:** DER + `-traditional` encryption limitation; overwriting same file is non-atomic.
- **Study notes:** History captures important 4.0 behavior changes for key encryption semantics.

## `sources/security/openssl/doc/man1/openssl-pkeyparam.pod.in`
- **Purpose:** Handles public key parameter objects (check/print/write).
- **Important symbols/config:** `-check`, `-text`, `-noout`; only PEM supported.
- **Dependencies:** Parameter PEM headers to infer key type.
- **Integration role:** Narrow utility for parameter files consumed by key generation commands.
- **Risks:** No `-inform/-outform` may surprise users expecting DER workflows.
- **Study notes:** Simple but important in DSA/DH/EC parameter pipelines.

## `sources/security/openssl/doc/man1/openssl-pkeyutl.pod.in`
- **Purpose:** Low-level asymmetric operations hub (sign/verify/encrypt/decrypt/derive/KEM/KDF).
- **Important symbols/config:** Operation flags (`-sign`, `-verify`, `-derive`, `-encap`, `-decap`), `-rawin`, `-digest`, `-pkeyopt`, `-pkeyopt_passin`, algorithm-specific option blocks.
- **Dependencies:** EVP_PKEY operation APIs and many algorithm manpages (RSA/EC/SM2/EdDSA/ML-DSA/ML-KEM/SLH-DSA).
- **Integration role:** Power-user and testing interface exposing fine-grained crypto controls not present in high-level commands.
- **Risks:** Easy misuse of raw-vs-digest semantics; padding/options errors can create insecure or non-interoperable outputs.
- **Study notes:** Versioned behavior changes (3.5 rawin/digest implications, 4.1 mmap note) are operationally significant.

## `sources/security/openssl/doc/man1/openssl-prime.pod.in`
- **Purpose:** Prime checking and generation utility.
- **Important symbols/config:** `-generate`, `-bits`, `-safe`, `-hex`, `-in`; `-checks` documented as ignored.
- **Dependencies:** OpenSSL BN primality routines/provider plumbing.
- **Integration role:** Quick CLI support for cryptographic parameter experiments/tests.
- **Risks:** Ignored `-checks` could mislead users expecting tunable confidence rounds.
- **Study notes:** Input interpretation differs with `-hex`; output behavior differs between check/generate modes.

## `sources/security/openssl/doc/man1/openssl-rand.pod.in`
- **Purpose:** Generates CSPRNG output bytes.
- **Important symbols/config:** numeric size with binary suffixes or `max`, output encodings `-base64/-hex`.
- **Dependencies:** `RAND_bytes(3)` and trusted OS entropy seeding.
- **Integration role:** Common utility in scripts for tokens/keys/nonces.
- **Risks:** Output to terminal/logs may leak secrets; command fails if seeding fails.
- **Study notes:** Security-level and maximum byte semantics are explicitly tied to NIST guidance.

## `sources/security/openssl/doc/man1/openssl-rehash.pod.in`
- **Purpose:** Creates hash-named cert/CRL links (or copies) in trust directories.
- **Important symbols/config:** `-old`, `-compat`, `-n`, `-v`; env vars `SSL_CERT_DIR`, `OPENSSL`, `PATH`.
- **Dependencies:** Certificate/CRL parsing and hash naming conventions used by OpenSSL lookup.
- **Integration role:** Operational maintenance tool for CA path stores.
- **Risks:** By default removes existing hash-like links, possibly clobbering non-OpenSSL uses; requires write perms.
- **Study notes:** Crucial for “hash format” trust path behavior referenced by many TLS commands.

## `sources/security/openssl/doc/man1/openssl-req.pod.in`
- **Purpose:** Creates/processes PKCS#10 CSRs and can issue self-signed or micro-CA certs.
- **Important symbols/config:** CSR/cert mode pivots (`-new`, `-newkey`, `-x509`, `-CA`), extension controls (`-extensions`, `-addext`, `-copy_extensions`), config sectioning (`-config`, `-section`), key encryption control (`-cipher`, `-noenc`).
- **Dependencies:** OpenSSL config syntax, X.509 extension config, passphrase options, keygen backends.
- **Integration role:** Central certificate request workflow command bridging key generation, CSR content, and lightweight signing.
- **Risks:** Complex option interactions; extension copying can unintentionally propagate dangerous SAN/EKU data.
- **Study notes:** History flags important behavior shifts (default cipher changes, extension handling changes in 4.0).

## `sources/security/openssl/doc/man1/openssl-rsa.pod.in`
- **Purpose:** RSA-only key conversion/inspection utility.
- **Important symbols/config:** format flags, cipher flags (PEM-only encryption), `-check`, `-traditional`, `-RSAPublicKey_in/out`.
- **Dependencies:** Passphrase options and format handlers.
- **Integration role:** Legacy-focused counterpart to `pkey` for RSA-specific workflows.
- **Risks:** Advises against same input/output filename; legacy encryption/padding expectations may confuse users.
- **Study notes:** Manpage itself points to `openssl-pkey(1)` as superset.

## `sources/security/openssl/doc/man1/openssl-rsautl.pod.in`
- **Purpose:** Deprecated RSA primitive operation CLI (sign/verify/encrypt/decrypt).
- **Important symbols/config:** padding mode selectors (`-pkcs/-oaep/-x931/-raw`), `-asn1parse`, `-hexdump`.
- **Dependencies:** RSA primitives and passphrase options.
- **Integration role:** Kept for backward compatibility; replaced by `pkeyutl`.
- **Risks:** Primitive-level misuse and padding pitfalls; deprecated status implies future removal risk.
- **Study notes:** Extensive examples are educational for PKCS#1 structure understanding.

## `sources/security/openssl/doc/man1/openssl-s_client.pod.in`
- **Purpose:** Diagnostic SSL/TLS/QUIC client with extensive handshake, auth, and protocol test controls.
- **Important symbols/config:** connection setup (`-connect`, `-proxy`, `-starttls`), verification stores (`-verifyCA*`), OCSP/CT/ALPN/ECH/RPK options, interactive command modes.
- **Dependencies:** SSL_CONF option families, trust/verification subsystems, protocol-specific STARTTLS flows.
- **Integration role:** Primary troubleshooting tool for client-side TLS behavior and server interoperability.
- **Risks:** Many insecure/debug toggles can bypass verification; non-interactive EOF behavior can hang or close unexpectedly.
- **Study notes:** ECH and RPK options mark active feature growth area; history section helps version gating.

## `sources/security/openssl/doc/man1/openssl-s_server.pod.in`
- **Purpose:** Generic SSL/TLS test server with broad protocol and certificate controls.
- **Important symbols/config:** cert/key sets (`-cert/-key` and secondary `-dcert/-dkey`), client auth (`-verify/-Verify`), OCSP stapling options, simple HTTP emulation (`-www/-WWW/-HTTP`), ECH/RPK support.
- **Dependencies:** SSL_CONF server options, trust stores, OCSP retrieval, transport options (TCP/DTLS/SCTP/Unix sockets).
- **Integration role:** Server-side counterpart to `s_client` for interoperability testing, demos, and protocol debugging.
- **Risks:** Not production-grade; debug/test defaults and permissive verify behavior can misrepresent secure deployment posture.
- **Study notes:** Useful for reproducing handshake edge cases; history highlights rapid option growth (RPK/ECH/TFO/status_all).

