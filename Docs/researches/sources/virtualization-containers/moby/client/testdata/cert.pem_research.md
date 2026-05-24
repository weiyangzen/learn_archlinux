# Research: sources/virtualization-containers/moby/client/testdata/cert.pem

Source group: `group-032368-da16a4cbe116`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/client/testdata/ca.pem`

### Purpose
Test CA certificate used by `moby/client` TLS-from-env tests when `DOCKER_CERT_PATH=testdata/`.

### Important symbols / configuration
- X.509 CA cert (`CA:TRUE`, critical basic constraints).
- Subject/Issuer: `O=vincent` (self-signed CA).
- Key usage includes certificate signing.
- Validity: `2016-03-24` to `2019-03-09` (expired; acceptable for static fixture use).
- SHA-256 fingerprint: `6A:28:81:6B:...:2D:20`.

### Dependencies
- Consumed by `tlsconfig.Client` via `CAFile` in `client_options.go` (`WithTLSClientConfigFromEnv`).
- Behavior gated by env vars:
- `DOCKER_CERT_PATH` points to directory containing `ca.pem`.
- `DOCKER_TLS_VERIFY` controls verification mode (`InsecureSkipVerify` false when non-empty).

### Integration role
- Acts as trust anchor fixture for client TLS config building in env-based client initialization tests (`client/client_test.go`).

### Risks
- Expired cert can break real TLS validation if used beyond fixture context.
- If reused outside tests, creates insecure/fragile trust assumptions.

### Study notes
- This file is data-only; no code symbols.
- Relevant integration code is in `client/client_options.go` and `client/envvars.go`.

---

## FILE: `sources/virtualization-containers/moby/client/testdata/cert.pem`

### Purpose
Client certificate fixture loaded alongside `key.pem` for mTLS-oriented client config tests.

### Important symbols / configuration
- X.509 end-entity cert (`CA:FALSE`).
- Issuer: `O=vincent` (signed by `ca.pem`), Subject: `O=vincent.<bootstrap>`.
- EKU: `TLS Web Client Authentication`.
- Key usage: `Digital Signature`.
- Validity: `2016-03-24` to `2019-03-09` (expired).
- SHA-256 fingerprint: `68:3F:0E:59:...:BF:89`.

### Dependencies
- Loaded as `CertFile` by `tlsconfig.Client`.
- Must pair with matching private key in `key.pem`.

### Integration role
- Used in `client/client_test.go` scenarios where `DOCKER_CERT_PATH=testdata/` and optional `DOCKER_TLS_VERIFY=1`; validates client config construction path and env handling.

### Risks
- Expired cert unsuitable for live auth.
- Fixture certificate identity is synthetic; not suitable for identity-sensitive integration tests unless explicitly intended.

### Study notes
- Pair integrity verified: cert modulus matches key modulus.

---

## FILE: `sources/virtualization-containers/moby/client/testdata/key.pem`

### Purpose
RSA private key fixture corresponding to `cert.pem` for TLS client keypair loading tests.

### Important symbols / configuration
- PEM-encoded RSA private key (`BEGIN RSA PRIVATE KEY`), 2048-bit pair (from cert metadata).
- Matches `cert.pem` public key (modulus hash match).

### Dependencies
- Loaded as `KeyFile` by `tlsconfig.Client` together with `cert.pem`.
- Required whenever `DOCKER_CERT_PATH` is set in `WithTLSClientConfigFromEnv` (client cert load is expected).

### Integration role
- Enables successful `X509` keypair load in env-based client initialization test paths; missing/invalid key should fail setup early.

### Risks
- Private key in-repo is acceptable only as test fixture; high risk if accidentally reused in non-test contexts.
- PEM format is legacy PKCS#1 RSA; fine for tests, but not ideal as modern production key management practice.

### Study notes
- `client/client_test.go` confirms failure mode for bad cert path and success mode for `testdata/`, demonstrating this file’s direct role in test pass/fail behavior.

