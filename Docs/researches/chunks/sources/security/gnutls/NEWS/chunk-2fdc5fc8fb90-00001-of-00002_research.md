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
