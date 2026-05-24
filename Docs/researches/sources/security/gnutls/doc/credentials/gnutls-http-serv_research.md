# Research: sources/security/gnutls/doc/credentials/gnutls-http-serv

Source group: `group-026528-97dd3c357651`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/doc/credentials/Makefile.am`
- **Purpose**: Automake manifest for the `doc/credentials` area; defines subdirectory traversal and which credential/sample assets are shipped in release tarballs.
- **Important symbols/config**:
  - `SUBDIRS = srp x509` ensures recursive processing of SRP/X.509 credential material.
  - `EXTRA_DIST` includes helper script, cert templates, password files, and many DH parameter PEMs (RFC2409/3526/5054/5114/7919 sets).
- **Dependencies**: GNU Automake build flow; expects listed files/directories to exist for `make dist`.
- **Integration role**: Distribution glue for documentation/demo credential artifacts used by GnuTLS examples/tests.
- **Risks**:
  - Ships weak/legacy DH groups (e.g., 768/1024-bit) alongside modern ones; users may pick insecure defaults if not guided.
  - File list can silently drift if new artifacts are added but not placed in `EXTRA_DIST`.
- **Study notes**: Good map of all credential fixtures maintained for docs; useful index of supported DH parameter presets.

### FILE: `sources/security/gnutls/doc/credentials/ca.tmpl`
- **Purpose**: Template for generating a test CA certificate.
- **Important symbols/config**:
  - `cn = GnuTLS test CA`
  - `ca`, `cert_signing_key` flags indicate CA behavior/signing capability.
- **Dependencies**: Likely consumed by GnuTLS `certtool` template-based generation.
- **Integration role**: Root trust anchor for local X.509 demo chain.
- **Risks**: Test identity/value only; unsafe to treat as production PKI material.
- **Study notes**: Minimal CA profile, intentionally narrow for documentation.

### FILE: `sources/security/gnutls/doc/credentials/client.tmpl`
- **Purpose**: Template for a TLS client certificate.
- **Important symbols/config**:
  - `tls_www_client`, `encryption_key`, `signing_key`
  - `cn = GnuTLS test client`
- **Dependencies**: Template-driven cert generation tooling.
- **Integration role**: Client-auth fixture for mutual TLS examples/tests.
- **Risks**: Generic CN and test keys reduce realism for hostname/identity validation scenarios.
- **Study notes**: Encodes key usage + EKU expectations for client cert flows.

### FILE: `sources/security/gnutls/doc/credentials/gnutls-http-serv`
- **Purpose**: Convenience wrapper launching `gnutls-serv` in HTTP mode with multiple auth methods/cert types preloaded.
- **Important symbols/config**:
  - Calls `../../src/gnutls-serv --http`
  - Loads multiple X.509 cert/key pairs (RSA, DSA, ECC, RSA-PSS, GOST01)
  - Enables SRP (`--srppasswd`, `--srppasswdconf`) and PSK (`--pskpasswd`)
  - Pass-through args via `$*`
- **Dependencies**: Built `gnutls-serv` binary and referenced credential files under `x509/`, `srp/`, and local password files.
- **Integration role**: Quick multi-mechanism test server for docs/manual validation.
- **Risks**:
  - Uses `$*` unquoted (argument splitting/edge-case shell behavior); `"$@"` would be safer.
  - Relative paths make invocation location-sensitive.
  - Includes legacy algorithms (DSA/GOST01) that may be disabled in hardened builds.
- **Study notes**: Useful for rapidly exercising handshake negotiation across several cert/key types.

### FILE: `sources/security/gnutls/doc/credentials/params.pem`
- **Purpose**: Pre-generated DH parameters in PEM format.
- **Important symbols/config**: Single `BEGIN/END DH PARAMETERS` block.
- **Dependencies**: Consumed by tools/examples needing explicit finite-field DH params.
- **Integration role**: Static fixture to avoid runtime parameter generation cost in demos.
- **Risks**: Parameter strength/size is not labeled here; may be insufficient for modern security targets.
- **Study notes**: Cross-check against current recommended minimum FFDHE sizes before reuse.

### FILE: `sources/security/gnutls/doc/credentials/proxy.tmpl`
- **Purpose**: Minimal template for a “client proxy” certificate/request identity.
- **Important symbols/config**: Only `cn = GnuTLS test client proxy`.
- **Dependencies**: Template consumer tool (likely `certtool`).
- **Integration role**: Specialized identity fixture, probably for proxy-related cert examples.
- **Risks**: No explicit key usage/EKU constraints; behavior depends on tool defaults.
- **Study notes**: Sparse template highlights where defaults matter; verify generated extensions.

### FILE: `sources/security/gnutls/doc/credentials/psk-passwd.txt`
- **Purpose**: PSK user database fixture.
- **Important symbols/config**: `username:hexkey` records (`jas`, `test`, `test32`), including a longer key entry.
- **Dependencies**: Parsed by GnuTLS PSK auth paths (e.g., `--pskpasswd` in server script).
- **Integration role**: Enables PSK handshake testing without external provisioning.
- **Risks**:
  - Plaintext static secrets in repo are for testing only.
  - Weak operational hygiene if copied into real deployments.
- **Study notes**: Good reference for accepted file format and key encoding style.

### FILE: `sources/security/gnutls/doc/credentials/server.tmpl`
- **Purpose**: Template for TLS server certificate.
- **Important symbols/config**:
  - `organization`, `cn = test.gnutls.org`
  - `tls_www_server`, `encryption_key`, `signing_key`
  - `dns_name = test.gnutls.org` (SAN-like hostname binding)
- **Dependencies**: Template-driven cert generation tooling.
- **Integration role**: Main server identity fixture for HTTPS/TLS examples.
- **Risks**: Fixed hostname may not match local test endpoints unless hosts/DNS is adjusted.
- **Study notes**: Demonstrates inclusion of both CN and DNS name for server identity checks.

### FILE: `sources/security/gnutls/doc/credentials/srp-passwd.txt`
- **Purpose**: SRP verifier database entry fixture.
- **Important symbols/config**: One record with username plus long verifier/salt-like fields and parameter index.
- **Dependencies**: Used by SRP auth path (`--srppasswd`).
- **Integration role**: Allows SRP authentication tests without generating fresh verifiers each run.
- **Risks**: Static test verifiers; unsuitable for real auth storage practices.
- **Study notes**: Format appears compact and non-self-describing; pair with parser/tool docs when editing.

### FILE: `sources/security/gnutls/doc/credentials/srp-tpasswd.conf`
- **Purpose**: SRP parameter configuration table (group definitions referenced by SRP password entries).
- **Important symbols/config**: Lines prefixed by numeric IDs (`1:...:2`, etc.) containing large encoded group material.
- **Dependencies**: Used together with `srp-passwd.txt` via `--srppasswdconf`.
- **Integration role**: Supplies SRP group parameters required to validate SRP verifier records.
- **Risks**:
  - Manual edits are error-prone due to opaque long encoded values.
  - Potential mismatch risk if IDs/parameters diverge from `srp-passwd.txt` records.
- **Study notes**: Treat as generated/authoritative data blob; prefer regeneration tooling over hand-editing.

