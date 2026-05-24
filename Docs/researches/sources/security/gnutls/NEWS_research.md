# Research: sources/security/gnutls/NEWS

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/gnutls/NEWS`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/gnutls/NEWS/chunk-2fdc5fc8fb90-00001-of-00002_research.md` |
| 2 | 262144-433990 | `Docs/researches/chunks/sources/security/gnutls/NEWS/chunk-2fdc5fc8fb90-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2fdc5fc8fb90-00001-of-00002`

## CHUNK Notes: `sources/security/gnutls/NEWS` (bytes 0–262144)

### Purpose
`NEWS` is a user-visible release history for GnuTLS, not implementation code.  
This chunk spans recent releases (3.8.13, 2026-04-29) back into older 2.x lines, and is rich in:
- security advisories (`GNUTLS-SA-*`, `CVE-*`, CVSS),
- behavior changes,
- API/ABI additions/removals,
- build/configuration toggles.

### Important Symbols / Configuration
High-signal symbols and knobs repeatedly referenced:
- **Security policy/priorities**: `%NO_*`, `%FORCE_*`, `%COMPAT`, `%VERIFY_*`, `%SERVER_PRECEDENCE`, `%NO_TICKETS_TLS12`, `%DISABLE_TLS13_COMPAT_MODE`, etc.
- **Build flags**: `--enable-hpke`, `--enable-ktls`, `--with-leancrypto`, `--with-liboqs` (later removed), `--enable-strict-x509`, `--enable-crypto-auditing`, `--disable-dsa`, `--enable-afalg`.
- **System config model**: priority file (`[priorities]`, `[overrides]`), migration from hardcoded paths to `--sysconfdir`.
- **Major API families added/expanded**:
  - HPKE (`gnutls_hpke_*`)
  - PKCS#11 introspection and provider controls (`gnutls_pkcs11_*`)
  - TLS keying/session helpers (`gnutls_record_*`, ticket/key update APIs)
  - X.509/OCSP/name-constraint verification and extension APIs
  - FIPS operation-state/context APIs.

### Dependencies
This changelog shows strong dependency coupling to:
- **Nettle** (minimum bumps, 3.10 then support for 4.0 API changes),
- **libtasn1** (security/perf follow-ups),
- **PKCS#11 stack / p11-kit**,
- optional crypto backends/features (leancrypto/liboqs transitions, kernel TLS, AF_ALG, TPM2, compression libs).

### Integration Role
In a repo-wide security research context, this file is a **timeline index** for:
- when specific vulnerabilities were fixed,
- when cryptographic defaults changed,
- when risky/legacy features were disabled/deprecated,
- which APIs/config flags gate behavior in deployed builds.
It is useful for correlating version-to-risk and config-to-exposure.

### Risks / Caveats
- `NEWS` is descriptive, not authoritative for exact patch semantics.
- Branch backports create repeated entries across release lines (possible confusion without version discipline).
- Some entries describe “technology preview” or draft-standard features (HPKE/PQC eras), implying potential API churn.
- Security-relevant behavior is often configuration-dependent; defaults changed over time.

### Study Notes
- **2025–2026 focus**: many high-severity DTLS reassembly flaws and certificate validation edge-case fixes; strong signal to audit DTLS and PKIX paths first.
- **Certificate verification logic** (name constraints, SAN/CN fallback, OCSP multi-entry handling) is a recurring bug cluster across years.
- **PKCS#11** handling is repeatedly touched (memory safety, object semantics, provider model), indicating persistent complexity.
- **PQC transition** timeline is explicit: liboqs introduced/expanded, then removed in favor of leancrypto.
- Next step for deeper research: map each listed CVE/GNUTLS-SA to source commits/tests and verify whether downstream packaging enables/disables the relevant feature paths.

### Chunk 2: `chunk-2fdc5fc8fb90-00002-of-00002`

## `sources/security/gnutls/NEWS` (chunk `2fdc5fc8fb90-00002-of-00002`)

### Purpose
This chunk is a long historical changelog segment (roughly 2000–2009 era entries) documenting GnuTLS release-by-release changes: security fixes, API/ABI updates, CLI/tool behavior changes, portability work, and crypto/protocol feature evolution.

### Important symbols / configuration surfaced in this chunk
- **Security advisories/CVEs:** multiple `GNUTLS-SA-*` entries and at least one CVE (`CVE-2008-4989`) tied to X.509 chain validation.
- **API expansion themes:**
  - Crypto backend registration (`gnutls_crypto_*_register*`, `gnutls_ext_register`).
  - Algorithm introspection (`gnutls_pk_list/get_*`, `gnutls_sign_list/get_*`, name/id helpers).
  - X.509/OpenPGP growth and renames (`gnutls_x509_*`, `gnutls_openpgp_*`, many deprecations/mappings).
  - Priority and compatibility controls (`gnutls_priority_*`, padding/compatibility toggles).
- **Behavioral constants/compat aliases:**
  - Namespace corrections (`TLS_MASTER_SIZE` -> `GNUTLS_MASTER_SIZE`, similarly random size symbols).
  - Verification and handshake controls (e.g., handshake size limits, insecure signature flags in older lines).
- **Configure/build toggles repeatedly referenced:**
  - Compression and cipher feature gates (`--with-lzo`, `--disable-camellia`, `--enable-opaque-prf-input=*`).
  - Platform/packaging knobs (MinGW/Windows handling, autotools/libtool/gnulib updates).

### Dependencies and external components
- Heavy coupling to **libgcrypt**, **libtasn1**, **OpenCDK**, **gnulib**, autotools stack.
- Frequent branch backports indicate parallel maintenance across `2.6/2.5/2.4/2.3/2.2/2.1/2.0/1.x/0.x`.
- Mentions interoperability with external ecosystems (OpenSSL compat layer, GnuPG behaviors, Windows networking APIs).

### Integration role in the repository
- Serves as a **primary upstream provenance source** for:
  - When and why APIs appeared/changed/deprecated.
  - Security timeline and patch intent.
  - Build-time feature expectations and dependency constraints.
- Useful for mapping package/version selection decisions in security-focused distro learning material.

### Risks / caveats when using this source
- **Not normative spec text**: NEWS describes intent/history, not complete API contract.
- **Very old historical span**: guidance may be obsolete for modern GnuTLS; avoid applying old defaults blindly.
- **Branch duplication/backports** can make chronology confusing (same fix appears under multiple branches).
- Starts mid-line in this chunk (partial-file context), so some top context is missing.

### Study notes
- Read this file as a **timeline index**, then confirm details in corresponding headers/manpages/security advisories.
- Track three parallel threads while studying:
  1. **Security hardening** (chain validation, Bleichenbacher-related fixes, crash/DoS fixes).
  2. **API migration pressure** (renames/deprecations/compat shims).
  3. **Portability/build-system evolution** (Windows, MinGW, toolchain, bundled deps).
- For deep research, extract a table: `release -> security issue -> API/ABI delta -> config/dependency impact`.
