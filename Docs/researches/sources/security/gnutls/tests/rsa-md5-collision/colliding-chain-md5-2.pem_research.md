# Research: sources/security/gnutls/tests/rsa-md5-collision/colliding-chain-md5-2.pem

Source group: `group-026732-a953d4c54aa3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnutls/tests/rsa-md5-collision/README`

**Purpose**
- Documents the test corpus for MD5-collision-based RSA certificate validation failures in GnuTLS.
- Explains that the included colliding X.509 chains come from the HashClash “Target Colliding Certificates” work and are used to ensure rejection.

**Important symbols / configuration**
- Mentions the `rsa-md5-collision` self-test script as the consumer of these artifacts.
- Includes embedded email thread confirming permission from Marc Stevens, Arjen Lenstra, and Benne de Weger to redistribute the certificate files under a permissive notice.
- Final licensing text at bottom is the operative redistribution condition for this file/data.

**Dependencies**
- Depends on historical external source material (`win.tue.nl/hashclash/...`) for provenance.
- Depends on the local test script and PEM files for practical test execution.

**Integration role**
- Serves as provenance + legal-justification metadata for test fixtures committed into GnuTLS.
- Supports auditability for why intentionally “forgable/broken” certs are present in-tree.

**Risks**
- Historical email-embedded license evidence is easy to overlook; compliance checks may miss it if tooling only scans canonical license files.
- README text includes a typo in proposed year in quoted mail (`1996` vs intended `2006`), which could confuse legal review if not read in full context.

**Study notes**
- Key security takeaway: test ensures rejection even when certificates look structurally valid but rely on RSA-MD5 collision properties.
- This README is as much legal context as technical context.

---

## `sources/security/gnutls/tests/rsa-md5-collision/colliding-chain-md5-1.pem`

**Purpose**
- Test fixture containing a two-certificate chain signed with `RSA-MD5`, intended to be rejected.
- Represents identity variant #1 (`O=Collisionairs, CN=Arjen K. Lenstra`) in the collision pair.

**Important symbols / configuration**
- Leaf cert:
  - Serial `010c0001`, validity `2006-01-01` to `2007-12-31`.
  - Signature algorithm `RSA-MD5` (explicit warning in metadata).
  - Very large RSA public key (8192 bits).
- CA cert:
  - Subject `CN=Hash Collision CA`, serial `02181144`.
  - `Basic Constraints: CA:TRUE, pathLen:0`, key usage for cert signing.
  - Also signed with `RSA-MD5`.
- Includes deterministic identifiers useful for fixture sanity checks: SHA1/SHA256 fingerprints and key IDs.

**Dependencies**
- Consumed by `rsa-md5-collision.sh` via `certtool --verify-chain`.
- Verification semantics depend on GnuTLS policy classifying MD5 signatures as insecure.

**Integration role**
- One half of the “same-signature, different identity” collision demonstration.
- Used to assert that chain verification fails with expected “insecure algorithm” diagnostics.

**Risks**
- Large inline cert dump increases maintenance friction and can obscure meaningful diffs.
- Test oracle relies on text output matching; parser fragility can cause false failures if wording changes upstream.

**Study notes**
- Compare this file against `colliding-chain-md5-2.pem`: same CA and same MD5 signature bytes, but different leaf identity/public-key details.
- Useful artifact for regression testing policy hardening, not for cryptographic correctness testing.

---

## `sources/security/gnutls/tests/rsa-md5-collision/colliding-chain-md5-2.pem`

**Purpose**
- Second collision fixture chain; designed to differ in leaf identity while preserving the MD5-collision attack structure.
- Represents identity variant #2 (`O=Collision Factory, CN=Marc Stevens`).

**Important symbols / configuration**
- Leaf cert:
  - Serial `020c0001`, validity `2006-01-01` to `2007-12-31`.
  - Signature algorithm `RSA-MD5`, marked broken/forgable.
  - RSA key shown as 8189-bit (“High”) with many near-identical regions to chain #1 but controlled differences.
- CA cert:
  - Same CA cert as in chain #1 (same serial/fingerprints), also `RSA-MD5`.
- Leaf signature block appears identical to chain #1, aligning with collision-test intent.

**Dependencies**
- Also consumed by `rsa-md5-collision.sh` under the same `certtool --verify-chain` path.
- Depends on MD5 rejection policy and stable diagnostics.

**Integration role**
- Paired negative test vector to prevent single-input overfitting in verification logic.
- Demonstrates that rejection is policy-based (algorithm insecurity), not specific to one DN/subject.

**Risks**
- As with chain #1, output-format coupling in the shell test can break if diagnostic strings change.
- Fixture readability is low; accidental corruption is hard to spot without fingerprint checks.

**Study notes**
- Diffing #1 vs #2 is instructive for understanding chosen-prefix/target-collision style cert manipulation.
- Strong candidate for adding automated fingerprint assertions if test robustness ever needs improvement.

---

## `sources/security/gnutls/tests/rsa-md5-collision/rsa-md5-collision.sh`

**Purpose**
- Automated negative test: verifies both colliding certificate chains are rejected by `certtool` at a historical validation time.

**Important symbols / configuration**
- `CERTTOOL` default: `../src/certtool${EXEEXT}`; skips test with exit `77` if missing.
- Uses `--attime "2006-10-01"` to evaluate within cert validity windows.
- Verifies each chain with `--verify-chain --infile ... --outfile TMP`.
- Expected behavior:
  - `certtool` must return non-zero.
  - Output must contain both `Not verified.` and `insecure algorithm`.
- Imports shared harness helpers: `. ${srcdir}/scripts/common.sh`.
- Sets `ASAN_OPTIONS=detect_leaks=0` to suppress leak checks during this test run.

**Dependencies**
- Runtime: POSIX shell, `certtool`, `grep`, local PEM fixtures, common test script.
- Semantic dependency: GnuTLS verification engine emits expected rejection text for insecure MD5 signatures.

**Integration role**
- Regression guard in GnuTLS test suite against accidental acceptance of MD5-signed chains/collision artifacts.
- Ensures both collision variants fail, strengthening confidence in algorithm-policy enforcement.

**Risks**
- String-matching oracle is brittle across localization/message wording changes.
- Temporary files are cleaned only on success path; early exits can leave artifacts.
- No `set -e`/trap; failures are handled manually, increasing chance of inconsistent cleanup behavior.

**Study notes**
- Exit-code contract follows Automake-style test semantics (`77` = skipped).
- If modernizing, consider structured output checks (machine-readable mode) and trap-based tempfile cleanup while keeping backward compatibility.

