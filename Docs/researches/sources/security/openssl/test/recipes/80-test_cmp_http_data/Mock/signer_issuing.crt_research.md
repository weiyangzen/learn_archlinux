# Research: sources/security/openssl/test/recipes/80-test_cmp_http_data/Mock/signer_issuing.crt

Source group: `group-027189-f6f24f3ae0d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `Mock/random.bin`
- **Purpose:** Opaque binary test fixture, likely consumed as arbitrary/random payload input by CMP HTTP tests.
- **Important data:** No parseable text structure; not PEM/ASN.1 in plain view.
- **Dependencies / integration:** Only meaningful when referenced by test code/scripts in `80-test_cmp_http_data`; acts as raw bytes, not config.
- **Risks:** Easy to treat as text accidentally; line-ending/tooling corruption would invalidate deterministic test behavior.
- **Study notes:** Confirm where it is loaded (`rg "random.bin"`), and verify expected size/hash for fixture integrity.

### `Mock/root.crt`
- **Purpose:** Root CA certificate fixture for trust-anchor scenarios.
- **Important symbols/config:** Subject/Issuer `C=AU, ST=Some-State, O=Internet Widgits Pty Ltd, CN=rootCA`; self-signed; long validity (2015-07-02 to 2035-07-02).
- **Dependencies / integration:** Used as a trust root for signer-related chain validation (paired with files like `signer_root.crt`).
- **Risks:** Legacy-style demo identity and long lifetime can hide real-world policy issues if reused outside tests.
- **Study notes:** Compare thumbprint and key with `signer_root.crt` to verify they are identical copies.

### `Mock/root_expired.crt`
- **Purpose:** Expired root CA fixture for negative/validation-failure tests.
- **Important symbols/config:** Same rootCA subject style; validity window is already past (2023-01-27 to 2023-01-26 UTC), intentionally invalid by time.
- **Dependencies / integration:** Expected to trigger cert-time failure paths unless time checking is explicitly disabled.
- **Risks:** If test config sets `no_check_time`, this file may not fail as expected.
- **Study notes:** Good probe for “time checks disabled vs enabled” behavior in CMP flows.

### `Mock/server.cnf`
- **Purpose:** OpenSSL CMP mock server runtime config.
- **Important symbols/config:** `port=0` (ephemeral), `srv_cert=server.crt`, `srv_key=server.key`, `srv_secret=pass:test`, `no_check_time=1`, `srv_trusted=signer_root.crt`, response cert/key/CRL/capubs fields, `verbosity=7`.
- **Dependencies / integration:** Binds server identity material and response artifacts (`newWithNew.pem`, etc.) into mock CMP responder behavior.
- **Risks:** `no_check_time=1` can mask expiry issues; embedded secret is test-only; key paths are local-file fragile.
- **Study notes:** This file is central for server-side behavior toggles during recipe execution.

### `Mock/server.crt`
- **Purpose:** TLS/server identity certificate for CMP mock endpoint.
- **Important symbols/config:** Subject `CN=server.example`; issuer `CN=Root CA`; SAN includes `server.example`; very long validity (2024 to 2127).
- **Dependencies / integration:** Must match `server.key`; referenced by both server config (`srv_cert`) and client config (`server_cert`, `expect_sender`).
- **Risks:** Extremely long validity and test CA issuance are non-production assumptions.
- **Study notes:** Verify chain target against `trusted.crt`/`ca_dn` in `test.cnf` (there are multiple roots in this fixture set).

### `Mock/server.key`
- **Purpose:** Private key for `server.crt`.
- **Important symbols/config:** Unencrypted PKCS#8 PEM (`BEGIN PRIVATE KEY`), RSA key material.
- **Dependencies / integration:** Loaded via `srv_key=server.key`; must cryptographically pair with `server.crt`.
- **Risks:** Plaintext private key in repo (acceptable for test fixtures only); accidental reuse is high-risk.
- **Study notes:** Pair check command: `openssl x509 -noout -modulus -in server.crt | openssl md5` vs key modulus.

### `Mock/signer.crt`
- **Purpose:** Concatenated certificate chain fixture for signer credentials.
- **Important symbols/config:** Contains multiple certs in order: leaf (`CN=leaf`), intermediate (`CN=subinterCA`), and higher intermediate/root-adjacent (`CN=interCA`).
- **Dependencies / integration:** Referenced as `cert=signer.crt` in `test.cnf`; used with `signer.p12` key container.
- **Risks:** Multi-cert PEM ordering matters; wrong order can break chain-building in strict consumers.
- **Study notes:** Useful to test extracert handling and chain discovery behavior.

### `Mock/signer.key`
- **Purpose:** RSA private key matching signer leaf cert.
- **Important symbols/config:** Traditional PKCS#1 PEM (`BEGIN RSA PRIVATE KEY`), plaintext.
- **Dependencies / integration:** Alternative key material to PKCS#12; `test.cnf` also sets `newkey=signer.key`.
- **Risks:** Plain private key in repository; key/cert mismatch can silently break enrollment/signature tests.
- **Study notes:** Confirm whether tests prefer `key=signer.p12` or direct PEM depending on scenario.

### `Mock/signer.p12`
- **Purpose:** PKCS#12 container for signer key/cert(s), used as credential bundle.
- **Important symbols/config:** Binary ASN.1 blob; password expected as `pass:12345` from `test.cnf`.
- **Dependencies / integration:** `key=signer.p12`, `keypass=pass:12345` in client config; likely used for CMP message protection/signing.
- **Risks:** Binary fixture is opaque in diffs; password coupling is brittle.
- **Study notes:** Inspect with `openssl pkcs12 -info -in signer.p12` (using the configured password) to enumerate contained certs and key aliases.

### `Mock/signer_issuing.crt`
- **Purpose:** Issuing-cert bundle for server/client extra-cert scenarios.
- **Important symbols/config:** Starts with self-issued `O=openssl_cmp` cert, then includes `subinterCA` and `interCA` chain elements.
- **Dependencies / integration:** Referenced by `rsp_extracerts = signer_issuing.crt` in `server.cnf`.
- **Risks:** Mixed CA sets (`openssl_cmp` and AU/Internet Widgits chain) can create ambiguous path-building outcomes.
- **Study notes:** Good fixture for testing extra-cert publication and chain selection ambiguity.

### `Mock/signer_only.crt`
- **Purpose:** Leaf-only signer certificate fixture.
- **Important symbols/config:** Single cert for subject `CN=leaf` issued by `CN=subinterCA`.
- **Dependencies / integration:** Used as `ref_cert` and `rsp_cert` in `server.cnf` to force specific responder identity behavior.
- **Risks:** Without accompanying chain, verification depends on external trust/intermediates.
- **Study notes:** Contrasts with `signer.crt` multi-cert chain to test “leaf-only vs bundled chain” behavior.

### `Mock/signer_root.crt`
- **Purpose:** Root certificate for signer trust path.
- **Important symbols/config:** Same rootCA certificate content as `root.crt` (self-signed, AU/Some-State/Internet Widgits).
- **Dependencies / integration:** Used as `srv_trusted` and `out_trusted` in mock configurations.
- **Risks:** Duplicate root files can drift if one is replaced independently.
- **Study notes:** Track whether tests distinguish `root.crt` vs `signer_root.crt` semantically or just by filename.

### `Mock/test.cnf`
- **Purpose:** Main client-side CMP test configuration template with scenario overlays.
- **Important symbols/config:** `[default]` sets baseline (`trusted`, `cmd=ir`, `total_timeout=120`); `[Mock]` binds mock host/port/TLS, sender expectations, credentials (`cert=signer.crt`, `key=signer.p12`, `pbm_secret=pass:test`), and subject/request defaults; additional sections reset/scope options and define extensions (`certificatePolicies`, SAN templates, invalid SAN case).
- **Dependencies / integration:** Central orchestrator tying all cert/key fixtures, request modes, verification controls, and extension templates.
- **Risks:** Many mutable knobs can cause hidden cross-test coupling; `server_port=0` and dynamic server resolution require robust harness parsing.
- **Study notes:** Most important file for understanding scenario matrix; map section usage to recipe invocations first.

### `Mock/trusted.crt`
- **Purpose:** Alternate trust anchor for mock server certificate chain.
- **Important symbols/config:** Subject/Issuer `CN=Root CA`; validity 2016 to 2116; self-signed.
- **Dependencies / integration:** Referenced as default `trusted=trusted.crt` and used with `ca_dn=/CN=Root CA` in `test.cnf`.
- **Risks:** Different root identity set from `rootCA` files (`root.crt`/`signer_root.crt`) can confuse path expectations.
- **Study notes:** Distinguish “Root CA” chain (server-side) from “rootCA” chain (signer-side) when debugging trust failures.

### `Mock/wrong_csr.pem`
- **Purpose:** Intentionally problematic CSR fixture for negative testing.
- **Important symbols/config:** CSR with exaggerated/atypical DN field lengths and unusual subject profile; signed request structure is syntactically valid PEM.
- **Dependencies / integration:** Used where enrollment should reject malformed/unacceptable request attributes.
- **Risks:** If validation is too permissive, this CSR may pass unexpectedly and mask policy enforcement gaps.
- **Study notes:** Pair with tests that assert strict subject/extension policy checks and max-field handling.

