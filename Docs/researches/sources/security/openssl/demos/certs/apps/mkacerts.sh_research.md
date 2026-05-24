# Research: sources/security/openssl/demos/certs/apps/mkacerts.sh

Source group: `group-026947-a160ad42b6d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/demos/certs/apps/apps.cnf`
- **Purpose:** OpenSSL config template for generating demo certs/CSRs in `demos/certs/apps`.
- **Important symbols/configuration:**
  - `HOME=.` and `CN="Not Defined"` provide fallback vars.
  - `config_diagnostics = 1` makes config errors fail loudly.
  - `[req]`: `prompt=no`, `distinguished_name=req_distinguished_name`, `default_bits=2048`, `string_mask=utf8only`.
  - `x509_extensions = v3_ca` makes self-signed `req -x509` default to CA extensions.
  - `[req_distinguished_name]` pulls `commonName` from `$ENV::CN`.
  - Extension profiles:
    - `usr_cert`: end-entity RSA usage (`digitalSignature`, `keyEncipherment`).
    - `ec_cert`: end-entity EC usage (`digitalSignature`, `keyAgreement`) + SKI/AKI.
    - `v3_ca`: CA constraints + cert/CRL signing usage.
- **Dependencies:** Consumed by `openssl req` and `openssl x509` in shell scripts; depends on env var `CN`.
- **Integration role:** Central policy file controlling subject and X.509 extensions across demo cert generation.
- **Risks:** No SAN/EKU profiles (modern TLS-incomplete); defaults are test-oriented; easy misuse outside demo context.
- **Study notes:** Compare how `usr_cert` vs `ec_cert` maps to algorithm-specific key usage.

### FILE: `sources/security/openssl/demos/certs/apps/ckey.pem`
- **Purpose:** RSA private key used for the demo client certificate flow.
- **Important symbols/configuration:** PKCS#1 PEM (`BEGIN RSA PRIVATE KEY`), unencrypted.
- **Dependencies:** Used by `mkacerts.sh` as `-key ckey.pem`.
- **Integration role:** Produces CSR (`creq.pem`) and is later appended to `client.pem`.
- **Risks:** Private key is committed in plaintext; must be treated as non-production test material only.
- **Study notes:** Track where this key is bound to `CN="Test Client Cert"` in script.

### FILE: `sources/security/openssl/demos/certs/apps/intkey.pem`
- **Purpose:** RSA private key for intermediate CA in demo chain.
- **Important symbols/configuration:** PKCS#1 PEM, unencrypted.
- **Dependencies:** Used by `mkacerts.sh` to sign end-entity certs (`-CAkey intkey.pem`).
- **Integration role:** Trust-chain middle signer between root and leaf certs.
- **Risks:** Exposed intermediate CA key in repo; catastrophic if reused elsewhere.
- **Study notes:** Pair with `intca.pem` output and `v3_ca` extension behavior.

### FILE: `sources/security/openssl/demos/certs/apps/mkacerts.sh`
- **Purpose:** Rebuilds demo PKI set (root CA, intermediate CA, client/server cert artifacts).
- **Important symbols/configuration:**
  - `opensslcmd()` wraps local build binary path with `LD_LIBRARY_PATH`.
  - Generates:
    - self-signed root (`root.pem`) using `rootkey.pem`,
    - intermediate CSR (`intreq.pem`) then signed as `intca.pem` with `v3_ca`,
    - client/server CSRs signed by intermediate with `usr_cert`.
  - Uses `CN=...` env override per cert request.
  - Final `verify` checks chain via `-CAfile root.pem -untrusted intca.pem`.
- **Dependencies:** Relative path `../../../apps/openssl`, key files (`rootkey.pem`, `intkey.pem`, `ckey.pem`, `skey*.pem`), and `apps.cnf`.
- **Integration role:** Main reproducible script for demo cert material consumed by app tests.
- **Risks:**
  - Output files named `.pem` include mixed content (subject/issuer text plus appended private keys), not clean cert-only PEM bundles.
  - `-CAcreateserial` side effects (`*.srl`) can affect reruns.
  - No SAN/EKU; not suitable for real TLS deployment.
- **Study notes:** Validate output semantics before reusing in tooling expecting strict PEM cert blocks.

### FILE: `sources/security/openssl/demos/certs/apps/mkxcerts.sh`
- **Purpose:** Generates multiple self-signed certs across algorithms/signatures for multi-certificate testing.
- **Important symbols/configuration:**
  - RSA self-signed certs: SHA-1, SHA-256, SHA-512 (`tsha1.pem`, `tsha256.pem`, `tsha512.pem`).
  - EC params generation: `P-256`, `P-384`.
  - EC self-signed certs with `ec_cert` extensions: `tecp256.pem`, `tecp384.pem`.
- **Dependencies:** Same local `openssl` wrapper and `apps.cnf`.
- **Integration role:** Provides algorithm-diverse fixtures for selection/compatibility tests.
- **Risks:** Includes SHA-1 artifact intentionally; deprecated for security use. Duplicate `-nodes` flags suggest script hygiene issue (harmless but noisy).
- **Study notes:** Good target for studying certificate selection logic by signature algorithm and key type.

### FILE: `sources/security/openssl/demos/certs/apps/rootkey.pem`
- **Purpose:** RSA private key for demo root CA.
- **Important symbols/configuration:** PKCS#1 PEM, unencrypted.
- **Dependencies:** Used in `mkacerts.sh` for root self-sign and intermediate signing.
- **Integration role:** Trust anchor key for generated test chain.
- **Risks:** Plaintext root CA private key committed; strictly unsafe outside isolated demos.
- **Study notes:** Root cert/key are co-located and reused across rebuilds, so outputs are deterministic-ish apart from serial/timing fields.

### FILE: `sources/security/openssl/demos/certs/apps/skey.pem`
- **Purpose:** RSA private key for primary demo server cert.
- **Important symbols/configuration:** PKCS#1 PEM, unencrypted.
- **Dependencies:** Used by `mkacerts.sh` (`-key skey.pem`), appended into `server.pem`.
- **Integration role:** Leaf key material for one server identity (`Test Server Cert`).
- **Risks:** Committed plaintext private key; no production use.
- **Study notes:** Compare with `skey2.pem` to understand multi-server fixture setup.

### FILE: `sources/security/openssl/demos/certs/apps/skey2.pem`
- **Purpose:** RSA private key for secondary demo server cert.
- **Important symbols/configuration:** PKCS#1 PEM, unencrypted.
- **Dependencies:** Used by `mkacerts.sh` (`-key skey2.pem`), appended into `server2.pem`.
- **Integration role:** Second leaf identity (`Test Server Cert #2`) for multi-cert/server test scenarios.
- **Risks:** Same plaintext key exposure risk as all demo keys.
- **Study notes:** Useful for tests that distinguish behavior across multiple server cert/key pairs under same intermediate CA.

