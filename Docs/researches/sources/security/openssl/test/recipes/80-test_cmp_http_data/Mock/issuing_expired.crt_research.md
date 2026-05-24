# Research: sources/security/openssl/test/recipes/80-test_cmp_http_data/Mock/issuing_expired.crt

Source group: `group-027188-b25eda6a5b9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `Mock/big_server.crt`
- **Purpose:** Large PEM bundle used to stress certificate-loading and HTTP/CMP payload handling.
- **Important symbols/configuration:** Starts with a small self-signed cert (`O=openssl_cmp`), then repeats a very large `google.com` cert block many times.
- **Dependencies:** PEM/X.509 parsing, cert-store loading, chain/extra-certs ingestion paths.
- **Integration role:** Likely fed as “server-side cert material” in large-input CMP HTTP tests.
- **Risks:** Duplicate cert spam can hide dedup/order bugs; very large input may trigger memory/time regressions.
- **Study notes:** Content pattern is intentionally redundant; size itself is the test vector.

## `Mock/big_trusted.crt`
- **Purpose:** Large trust-anchor bundle counterpart to `big_server.crt`.
- **Important symbols/configuration:** Same structure pattern: one local `openssl_cmp` cert plus many repeated large certs.
- **Dependencies:** Trust-store import/verification setup code.
- **Integration role:** Exercises `-trusted`/CA-store handling under oversized inputs.
- **Risks:** Expired/historical cert content is unsuitable outside tests; load-time overhead can be significant.
- **Study notes:** Compare behavior with normal `trusted.crt` to isolate size-related failures.

## `Mock/csr.pem`
- **Purpose:** PKCS#10 CSR test input.
- **Important symbols/configuration:** Subject `C=AU, ST=Some-State, O=Internet Widgits Pty Ltd, CN=leaf`; RSA 2048 public key.
- **Dependencies:** Private key in `new.key` (same keypair expected), CSR parsing/signing flows.
- **Integration role:** Used for enrollment-style CMP requests.
- **Risks:** Static fixture; if key/cert fixtures rotate, this can drift and fail matching checks.
- **Study notes:** Good baseline CSR for “valid request” paths.

## `Mock/empty.txt`
- **Purpose:** Empty-file negative/edge-case fixture.
- **Important symbols/configuration:** Zero bytes.
- **Dependencies:** File-loading and error-handling paths.
- **Integration role:** Validates behavior on empty inputs.
- **Risks:** Callers must fail cleanly (no null deref / confusing diagnostics).
- **Study notes:** Useful for parser robustness assertions.

## `Mock/issuing.crt`
- **Purpose:** Issuing-chain fixture with intermediate CAs.
- **Important symbols/configuration:** Contains two CA certs: `interCA` and `subinterCA` in one PEM file.
- **Dependencies:** Chain-building logic with multi-cert PEM input.
- **Integration role:** Supplies intermediate/untrusted certs for CMP server/client verification tests.
- **Risks:** PEM order assumptions can cause fragile behavior across loaders.
- **Study notes:** Check whether tests rely on both certs being present and correctly ordered.

## `Mock/issuing_expired.crt`
- **Purpose:** Expired/invalid issuing-cert negative fixture.
- **Important symbols/configuration:** `subinterCA` cert with historical validity window (intentionally non-current).
- **Dependencies:** Certificate time validation and rejection paths.
- **Integration role:** Ensures CMP/verification logic rejects expired issuers as expected.
- **Risks:** Time-based tests can be brittle if validation rules/tolerances change.
- **Study notes:** Keep this strictly test-only; it is intentionally not usable for real trust.

## `Mock/new.RSA2048.key`
- **Purpose:** Alternate RSA private-key fixture.
- **Important symbols/configuration:** PEM key lines are prefixed with `+`, unlike standard PEM formatting.
- **Dependencies:** Any consumer that preprocesses/normalizes lines before PEM decode.
- **Integration role:** Likely exercises malformed-or-transformed input handling.
- **Risks:** Easy to misuse as a normal key (it is not directly standard PEM as shown).
- **Study notes:** Distinct from `new.key`; likely intentional parser-edge data.

## `Mock/new.key`
- **Purpose:** Primary unencrypted RSA private key fixture.
- **Important symbols/configuration:** PKCS#1 RSA private key; matches `csr.pem`/`new_pub.key` public material.
- **Dependencies:** CSR generation/verification and client-auth signing paths.
- **Integration role:** Default “working key” for positive CMP flows.
- **Risks:** Unencrypted key in repo is acceptable only because this is mock test data.
- **Study notes:** Treat as canonical keypair anchor for several fixtures.

## `Mock/newWithNew.pem`
- **Purpose:** Combined new key + cert fixture for key-update scenarios.
- **Important symbols/configuration:** PKCS#8 private key (Ed25519-style) plus cert with same `CN=Root CA`.
- **Dependencies:** PEM bundle parsing for mixed key+cert files.
- **Integration role:** Part of “old/new” certificate set used in CMP root-CA-key-update style tests.
- **Risks:** Algorithm mismatch against RSA-era fixtures can expose unsupported-path bugs.
- **Study notes:** Verify consumer supports modern key types in addition to RSA.

## `Mock/newWithOld.pem`
- **Purpose:** “New cert with old signer” style fixture.
- **Important symbols/configuration:** Certificate only; naming suggests cross-sign relation in old/new CA transition.
- **Dependencies:** Validation logic that correlates `oldWithOld/newWithNew/newWithOld/oldWithNew` sets.
- **Integration role:** Used when testing root CA key update semantics.
- **Risks:** Easy to misinterpret without the companion three files.
- **Study notes:** Analyze only as part of the full old/new tuple.

## `Mock/new_pass_12345.key`
- **Purpose:** Encrypted private-key fixture.
- **Important symbols/configuration:** `BEGIN ENCRYPTED PRIVATE KEY`; filename indicates passphrase `12345`.
- **Dependencies:** Key decryption/password callback paths.
- **Integration role:** Tests protected-key loading and wrong/right passphrase handling.
- **Risks:** Hardcoded weak passphrase is intentional for tests but insecure by design.
- **Study notes:** Pair with passphrase-source tests rather than raw key-load tests.

## `Mock/new_pub.key`
- **Purpose:** Public-key-only fixture.
- **Important symbols/configuration:** RSA public key matching `new.key`/`csr.pem`.
- **Dependencies:** Key comparison / proof-of-possession / public-key import logic.
- **Integration role:** Supports tests that should avoid private-key access.
- **Risks:** Drift if `new.key` changes without regenerating this file.
- **Study notes:** Useful for key matching assertions.

## `Mock/newcrl.pem`
- **Purpose:** “New” CRL fixture.
- **Important symbols/configuration:** X.509 CRL issued by `subinterCA`; later `thisUpdate/nextUpdate` window and revoked entry.
- **Dependencies:** CRL parsing, issuer matching, revocation checks.
- **Integration role:** Positive/updated-revocation data for CMP CRL-related flows.
- **Risks:** Time-window sensitivity and strict CRL policy differences across versions.
- **Study notes:** Compare with `oldcrl.pem` to test CRL replacement/update behavior.

## `Mock/oldWithNew.pem`
- **Purpose:** “Old cert with new signer” cross-link fixture.
- **Important symbols/configuration:** Certificate only; naming indicates old/new transition linkage.
- **Dependencies:** CA key-update verification logic across multiple related certs.
- **Integration role:** Companion to `oldWithOld.pem`, `newWithOld.pem`, `newWithNew.pem`.
- **Risks:** Standalone interpretation is misleading; intended as a set member.
- **Study notes:** Validate graph consistency, not just individual signature validity.

## `Mock/oldWithOld.pem`
- **Purpose:** Legacy root identity bundle fixture.
- **Important symbols/configuration:** Contains old private key + old root certificate in one file.
- **Dependencies:** Combined key+cert PEM readers, legacy-signature verification.
- **Integration role:** Baseline “old CA state” for key-update transition tests.
- **Risks:** Mixed-object PEM files can trigger loader-order bugs.
- **Study notes:** Anchor artifact for old/new transition matrix.

## `Mock/oldcrl.pem`
- **Purpose:** “Old” CRL baseline fixture.
- **Important symbols/configuration:** X.509 CRL from same issuer as `newcrl.pem`, with different dates/contents.
- **Dependencies:** CRL freshness comparison and replacement logic.
- **Integration role:** Used to test old-vs-new revocation data handling.
- **Risks:** If tests ignore update times, stale CRL may be incorrectly accepted.
- **Study notes:** Pairwise assertions with `newcrl.pem` are key (issuer same, content/version differs).

