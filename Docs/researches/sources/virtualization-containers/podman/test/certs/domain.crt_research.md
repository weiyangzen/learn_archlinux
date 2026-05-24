# Research: sources/virtualization-containers/podman/test/certs/domain.crt

Source group: `group-034805-536f490f6537`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/test/certs/README.md`
- **Purpose:** Documents how test TLS material is generated for Podman tests.
- **Important commands/config:**  
  - `certtool --generate-privkey --null-password --outfile=domain.key` creates an unencrypted RSA private key.  
  - `certtool --generate-self-signed ... --template=domain.cfg --outfile=domain.crt` creates a self-signed cert from the template.
- **Dependencies:** Requires `certtool` (GnuTLS tooling) and the local `domain.cfg`.
- **Integration role:** Acts as reproducible instructions for regenerating deterministic-ish test cert assets in this directory.
- **Risks:** Explicitly produces passwordless key material; safe only for test fixtures, not production.
- **Study notes:** The command loads the same key as CA key and leaf key, confirming self-signed test usage rather than a CA chain model.

### `sources/virtualization-containers/podman/test/certs/domain.cfg`
- **Purpose:** Template defining X.509 subject fields and certificate capabilities for generated test certs.
- **Important symbols/configuration:**  
  - Identity fields: `organization`, `unit`, `locality`, `state`, `country`, `cn`, `uid`, `dc`, `email`.  
  - Serial/SAN/lifetime: `serial = 1234`, `dns_name = "localhost"`, `expiration_days = -1` (no expiry).  
  - Key usage / EKU flags are very broad: `signing_key`, `encryption_key`, `cert_signing_key`, `tls_www_client`, `tls_www_server`, `code_signing_key`, etc.  
  - `key_purpose_oid = 2.5.29.37.0` (“anyExtendedKeyUsage”).
- **Dependencies:** Consumed by `certtool` template parser.
- **Integration role:** Defines a permissive localhost certificate profile for test scenarios that may need multiple key usages.
- **Risks:** Over-permissive extensions and non-expiring lifetime are insecure defaults outside tests.
- **Study notes:** Template is clearly synthetic (placeholder org/person data), reinforcing fixture intent.

### `sources/virtualization-containers/podman/test/certs/domain.crt`
- **Purpose:** Checked-in PEM certificate fixture used by tests.
- **Important symbols/configuration:**  
  - PEM-encoded X.509 cert (`BEGIN CERTIFICATE`).  
  - Subject/issuer appear identical (self-signed).  
  - Includes `localhost` SAN (consistent with `domain.cfg`).  
  - Extension set appears broad, matching template’s many usage flags.
- **Dependencies:** Used by TLS consumers in tests together with `domain.key`.
- **Integration role:** Enables deterministic TLS test runs without generating certs at runtime.
- **Risks:** Long-lived/self-signed cert with broad purposes should never be reused in non-test environments.
- **Study notes:** Stored artifact should match `README.md` generation flow; if regenerated, tests relying on exact bytes/fingerprint could change behavior.

### `sources/virtualization-containers/podman/test/certs/domain.key`
- **Purpose:** Checked-in PEM RSA private key paired with `domain.crt` for TLS test fixtures.
- **Important symbols/configuration:**  
  - PEM PKCS#1 RSA key (`BEGIN RSA PRIVATE KEY`).  
  - Unencrypted key material (as instructed by `--null-password`).
- **Dependencies:** Consumed by test TLS endpoints/clients alongside `domain.crt`.
- **Integration role:** Removes setup friction by bundling ready-to-use key material for automated tests.
- **Risks:** Sensitive-format private key in repository is acceptable only as non-production fixture; accidental reuse or copy into real deployments is a security risk.
- **Study notes:** Key and cert modulus/public key should correspond; regeneration must keep file pairing consistent.

