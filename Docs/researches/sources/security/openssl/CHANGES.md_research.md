# Research: sources/security/openssl/CHANGES.md

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/CHANGES.md`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/CHANGES.md/chunk-2312cb939027-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/CHANGES.md/chunk-2312cb939027-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/security/openssl/CHANGES.md/chunk-2312cb939027-00003-of-00004_research.md` |
| 4 | 786432-869620 | `Docs/researches/chunks/sources/security/openssl/CHANGES.md/chunk-2312cb939027-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2312cb939027-00001-of-00004`

### CHUNK Notes: `sources/security/openssl/CHANGES.md` (bytes 0–262144)

**File:** [CHANGES.md](/home/sansha/Github/learn_archlinux/sources/security/openssl/CHANGES.md)

**Purpose**
- This is the detailed, release-by-release technical changelog for OpenSSL (not a summary): API changes, behavior changes, security fixes (many CVEs), platform/build updates, and migration-impacting deprecations/removals.
- It complements `NEWS.md` (high-level) and migration docs (`ossl-migration-guide(7)`).

**Important symbols / configuration surface**
- Major API families repeatedly touched: `EVP_*`, `SSL_*`, `X509_*`, `ASN1_*`, `BIO_*`, `OSSL_*` (providers, params, store, lib context).
- Common migration/deprecation hotspots:
  - Deprecated/removed legacy APIs (e.g., ENGINE, legacy low-level crypto helpers, SSLv3/SSLv2-clienthello compatibility, assorted ASN.1/X509 helpers).
  - Provider-era replacements and fetch-based usage (`EVP_*_fetch`, provider params/properties).
- Build/runtime options with security or compatibility impact appear throughout, e.g.:
  - `no-engine`, `no-ec`, `enable-tls-deprecated-ec`, `enable-ec_explicit_curves`, `enable-static-vcruntime`, `no-http`, `no-apps`, `enable-fips-jitter`, `enable-sslkeylog`.
- CLI behavior changes are frequent (`openssl s_client`, `s_server`, `dgst`, `pkeyutl`, `x509`, `ca`, `req`, `list`, etc.).

**Dependencies and external references**
- Strong coupling to standards and policy docs: RFC 5280/7919/8998/9849/etc., NIST/FIPS documents.
- Cross-references to OpenSSL manpages and design docs (e.g., `SSL_get_value_uint(3)`, `fips_module(7)`, `doc/design/ech-api.md`).
- Security advisories are embedded inline via CVE entries across releases.

**Integration role in the repo**
- Acts as source-of-truth input for:
  - Security triage (what was fixed, severity/CVE timeline).
  - Upgrade planning and compatibility audits (what breaks, what is deprecated).
  - Build/packaging policy decisions (configure flags, default behavior shifts, platform support changes).
- For this repository’s “source research”, this file is primarily historical/decision-support metadata, not executable logic.

**Key risks when consuming this chunk**
- This is a partial view (chunk 1/4); conclusions about older releases are incomplete until remaining chunks are reviewed.
- Contains unreleased/future-dated section stubs (e.g., “Changes between 4.0 and 4.1 [xx XXX xxxx]”); do not treat as finalized release behavior.
- Backports and repeated entries across branches can cause false assumptions if version context is ignored.
- Many defaults changed over time (security level, protocol support, PKCS#12/PBKDF params, curve handling); copying old operational assumptions is risky.

**Study notes**
- Parse by release boundary first (`### Changes between ...`) and classify each item as: security fix, API/deprecation, behavioral default change, build/platform change.
- For migration work, prioritize 3.6→4.0 and 3.x provider/FIPS transitions; those sections carry the highest compatibility impact.
- Track CVE items separately with severity and affected surface (TLS path vs app-level parsing APIs like CMS/PKCS7/PKCS12).

### Chunk 2: `chunk-2312cb939027-00002-of-00004`

## CHUNK: `sources/security/openssl/CHANGES.md` (bytes 262144–524288)

### Purpose
This chunk is a historical security and compatibility ledger covering:
- Late OpenSSL 1.1.0 transition items (API/ABI/build-system shifts),
- Patch trains for 1.0.2 / 1.0.1 / 1.0.0 / 0.9.8,
- A dense sequence of CVE fixes (DoS, OOB read/write, side-channel, downgrade, cert-validation flaws).

It is primarily useful for vulnerability impact analysis, upgrade planning, and legacy behavior auditing.

### Important symbols / configuration knobs
High-signal APIs, flags, and build options mentioned:
- Protocol/version controls: `TLS_method()`, `SSL_set_min_proto_version()`, `SSL_set_max_proto_version()`, deprecation of `SSLv23_*`.
- Cipher/protocol hardening controls: `enable-weak-ssl-ciphers`, `enable-ssl2`, `enable-ssl3`, `SSL_OP_NO_SSLv2`, `SSL_OP_SINGLE_DH_USE`, `SSL_OP_NO_COMPRESSION`.
- Deprecation/API-compat controls: `OPENSSL_API_COMPAT`, `--api=1.1.0`, `no-deprecated`, `enable-deprecated`.
- Structural API changes: many structs made opaque (`RSA`, `DSA`, `DH`, `BIO`, `EVP_*_CTX`, etc.), new `*_new/free/reset` patterns.
- Build/config changes: unified build system, `configdata.pm`, `--prefix` vs `--openssldir`, default `shared`, PIC behavior, dynamic-engine toggles.
- Security-sensitive runtime semantics: auto-init/deinit, thread API replacement, ALPN/SNI callback order changes.

### Dependencies and coupling
- Tight coupling to TLS/DTLS state machine, X.509/CMS/PKCS7/ASN.1, BIGNUM, EVP, and ENGINE subsystems.
- Hardware-specific crypto paths materially affect risk profile (AES-NI, AVX2/ADX/BMI, Broadwell/Haswell behavior).
- Some fixes/behaviors depend on application-level usage (e.g., correct `SSL_free()` timing, avoiding unsafe renegotiation patterns, shutdown sequencing).

### Integration role
Within a security research repo, this chunk functions as:
- A branch-by-branch vulnerability provenance source (same CVE often appears across multiple maintained branches),
- A migration hazard map (API removals/deprecations and semantic behavior changes),
- A policy baseline source (default cipher/protocol tightening over time).

### Risks highlighted by this chunk
- Legacy branch exposure: numerous remotely triggerable DoS/OOB issues in old lines.
- Side-channel exposure is recurrent (RSA/DSA/ECDSA/ECC timing/cache/microarchitectural leaks).
- Misconfiguration risk: re-enabling weak protocols/ciphers (`SSLv2/SSLv3`, EXPORT/LOW/RC4/3DES) can negate upstream hardening.
- Upgrade breakage risk: opaque-struct transition and removed callbacks/options can silently break consumers.
- App-behavior-dependent security: some issues become exploitable only when callers misuse APIs (e.g., post-fatal-error I/O, double `SSL_shutdown()` paths).

### Study notes
- Build a matrix: `{CVE -> affected branch versions -> fixed version -> exploit preconditions}` from this log.
- Track repeated themes for secure coding guidance:
  - bounds/length validation,
  - memory lifecycle under error paths,
  - constant-time guarantees,
  - protocol state-machine strictness.
- For legacy compatibility work, prioritize auditing use of deprecated methods/options and old cleanup/init patterns.

### Chunk 3: `chunk-2312cb939027-00003-of-00004`

## Chunk Notes — `sources/security/openssl/CHANGES.md` (chunk-2312cb939027-00003-of-00004)

### Purpose
This chunk is a historical changelog segment covering many OpenSSL releases (roughly 0.9.8a/0.9.8-era back through 0.9.4-era entries). Its function is release provenance: security fixes (with CVEs), API/ABI evolution, build-system changes, and crypto/SSL behavior changes.

### Important symbols, options, and configuration
- Security/CVE anchors:
  - `CVE-2005-2969`, `CVE-2006-2940`, `CVE-2006-2937`, `CVE-2006-3738`, `CVE-2006-4343`, `CVE-2003-0078`, `CVE-2002-0656/0657/0659`, etc.
- Notable API evolution:
  - EVP/CTX lifecycle: `EVP_CIPHER_CTX_new/free`, `EVP_DigestFinal_ex`, `EVP_MD_CTX_copy_ex`, `EVP_CIPHER_CTX_set_padding`.
  - BIGNUM/BN context work: `BN_CTX_*`, `BN_GENCB`, `BN_mod_*`, `BN_nnmod`, const-time exponentiation flags.
  - EC/ECDSA/ECDH framework introduction and expansion: `EC_GROUP_*`, `EC_POINT_*`, named curves, GF(2^m) math.
  - ENGINE framework overhaul: dynamic loading, control commands, per-engine capabilities, shared-engine layout.
  - OCSP feature ramp-up: request/response creation, nonce handling, verification helpers.
- Build/config switches and compatibility gates:
  - `OPENSSL_NO_DEPRECATED`, `OPENSSL_NO_EC_BIN_PT_COMP`, `OPENSSL_USE_GMP`, `EXPORT_VAR_AS_FN`, `OPENSSL_ENGINES`.
  - Algorithm gating (`enable-xxx` / `no-xxx`), shared-library and platform target additions.
  - TLS/SSL options such as `SSL_OP_*` behaviors and cipher-list defaults.

### Dependencies and affected subsystems
- Core crypto modules: `crypto/bn`, `crypto/ec`, `crypto/evp`, `crypto/asn1`, `crypto/x509`, `crypto/engine`, `crypto/rand`.
- Protocol stack: `ssl/*` (record handling, handshake behavior, session logic, cipher selection).
- Tooling/apps: `openssl ca`, `req`, `x509`, `ocsp`, `s_client`, `s_server`, `pkcs7`, `pkcs12`, `speed`.
- External integrations: zlib (`zlib1.dll` behavior), hardware engines (AEP, SureWare, Broadcom, nCipher, GMP), Kerberos support.

### Integration role
In a repository-wide source research context, this file is a high-value timeline for:
- Mapping vulnerabilities to release boundaries.
- Explaining why legacy APIs/flags exist.
- Tracing behavioral changes that impact downstream packaging, compatibility, and hardening decisions.

### Risks and cautions
- High risk of misreading historical defaults as current best practice (many entries are legacy and compatibility-driven).
- Frequent ABI/API churn and deprecations can break old integrations when strict flags are enabled.
- Security semantics changed across releases (cipher defaults, rollback protections, blinding, const-time paths); version-specific interpretation is mandatory.
- Some features are explicitly marked experimental/untested in this period (e.g., early STORE notes).

### Study notes
- Treat this chunk as a migration/security timeline, not implementation docs.
- For practical analysis, index entries by:
  1. `CVE` and release tag,
  2. crypto primitive family (BN/EC/EVP/ASN1),
  3. runtime behavior flags (`SSL_OP_*`, `OPENSSL_NO_*`),
  4. engine/build-system changes.
- Cross-check any operational conclusion against the exact OpenSSL version in use.

### Chunk 4: `chunk-2312cb939027-00004-of-00004`

## `sources/security/openssl/CHANGES.md` (chunk `2312cb939027-00004-of-00004`)

**Purpose**
- This chunk is a historical changelog segment covering very early OpenSSL evolution (roughly 0.9.0b through 0.9.4, 1998–1999), plus a large link-reference footer for CVEs and standards.
- It captures API/ABI changes, security fixes, build/portability work, and app/tool behavior changes (`openssl` CLI subcommands, config handling, build scripts).

**Important symbols and configuration surfaced**
- Security-sensitive TLS/DH usage: `SSL_OP_SINGLE_DH_USE` warning with `DSA_dup_DH` to avoid small-subgroup attack exposure.
- API behavior flags: introduction of `SSL_MODE_*` (`SSL_MODE_ENABLE_PARTIAL_WRITE`, `SSL_MODE_ACCEPT_MOVING_WRITE_BUFFER`) separate from protocol `options`.
- Callback/API signature break: `pem_password_cb` gains `void *userdata`; new `SSL_CTX_set_default_passwd_cb_userdata`.
- RSA method plumbing: `RSA_FLAG_EXT_PKEY`, `RSA_get_default_method`, `RSA_set_method`, `RSA_get_method`, `RSA_check_key`.
- Threading/locking compatibility: `CRYPTO_num_locks`, `threads`/`no-threads` Configure options, memory debug controls (`CRYPTO_MEM_CHECK_*`, `-DCRYPTO_MDEBUG_*`).
- PKCS evolution: PKCS#5 v2.0, PKCS#8 support, `pkcs8` app, PBE parameter parsing changes (`EVP_PBE_CipherInit` signature changed; `EVP_PBE_ALGOR_CipherInit` removed).
- Type-safety migration: `STACK_OF` adoption, `sk_num`/`sk_value`/`sk_set` functions replacing fragile macro-style access.
- Build/config knobs: `no-<cipher>`, `--prefix`, `--openssldir`, `INSTALL_PREFIX`, `linux-shared`, RSAref/NASM/Win32-related generation scripts.
- CLI/config integration: `OPENSSL_CONF`/`SSLEAY_CONF`, new command options (`-showcerts`, `-strparse`, `-revoke`, etc.).

**Dependencies and ecosystem touchpoints**
- Heavy dependency on Perl-based tooling in `util/` (`mkdef.pl`, `mk1mf.pl`, `mkdir-p.pl`, `mklink.pl`, error generation scripts).
- Platform/assembler-specific paths for SPARC/MIPS/Alpha/Win32/NASM/Solaris/BS2000/etc., indicating broad portability matrix.
- Cross-cutting ties among `crypto/*`, `ssl/*`, and `apps/*` with frequent synchronized API and build-script updates.
- Link footer depends on external vulnerability and standards references (OpenSSL vulnerability pages, NIST, RFCs).

**Integration role in the repository**
- Serves as authoritative historical context for why legacy compatibility shims, odd APIs, and build flags may exist in downstream code/docs.
- Useful for tracing regression origins, especially around cert handling, PKCS paths, threading, and old CLI behavior assumptions.
- The trailing link reference block acts as a central citation dictionary for vulnerability/standards references elsewhere in the file.

**Risks and caveats**
- Content is historically valuable but operationally stale; many algorithms/settings mentioned are now weak or deprecated (e.g., export ciphers, SSLv2/old TLS handling).
- Multiple incompatible API transitions are documented; cherry-picking old snippets can silently break ABI/API expectations.
- Security advice is time-bound; modern hardening should not rely on 1998–1999 defaults.
- The large CVE link list includes many entries; consumers should validate relevance/version mapping before reuse.

**Study notes**
- Treat this chunk as migration archaeology: focus on inflection points (callback signatures, `STACK_OF`, PKCS/PBE rewrites, SSL mode/options split).
- If mapping legacy code, prioritize symbols called out here and verify when they were introduced/changed.
- Use the CVE/RFC reference footer as an index, not as proof of applicability to any specific branch/version.
