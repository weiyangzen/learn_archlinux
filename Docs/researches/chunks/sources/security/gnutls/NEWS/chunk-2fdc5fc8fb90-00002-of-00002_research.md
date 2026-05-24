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
