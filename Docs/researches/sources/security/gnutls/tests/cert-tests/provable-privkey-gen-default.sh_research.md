# Research: sources/security/gnutls/tests/cert-tests/provable-privkey-gen-default.sh

Source group: `group-026710-3aad5508a7f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/cert-tests/Makefile.am`
- **Purpose:** Automake manifest for cert-related test suite: ships test assets (`EXTRA_DIST`), selects runnable scripts (`dist_check_SCRIPTS`), and defines runtime env (`TESTS_ENVIRONMENT`).
- **Important symbols/config:** Feature gates (`STRICT_DER_TIME`, `WANT_TEST_SUITE`, `WINDOWS`, `ENABLE_DANE`, `ENABLE_GOST`, `ENABLE_DSA`, `ENABLE_FIPS140`, `DISABLE_BASH_TESTS`), `TESTS=$(dist_check_SCRIPTS)`, valgrind/ASAN wiring, `PKCS12_ITER_COUNT`, `GNUTLS_SYSTEM_PRIORITY_FILE`.
- **Dependencies:** `certtool`, `gnutls-cli/serv` (indirect via scripts), libtool/valgrind, many PEM/DER/P12/P7 fixtures and templates.
- **Integration role:** Central scheduler and environment contract for all scripts in this directory.
- **Risks/study notes:** Very large static asset list is brittle; script list has intentional duplication in append blocks; platform/feature conditionals are key to interpreting skips/failures.

### `sources/security/gnutls/tests/cert-tests/aki.sh`
- **Purpose:** Regression test for AKI certificate-info rendering parity.
- **Important symbols/config:** `CERTTOOL --certificate-info`, filters out `Algorithm Security Level` and warnings, diffs against source PEM.
- **Dependencies:** `certtool`, `data/aki-cert.pem`, optional valgrind wrapper.
- **Integration role:** Verifies stable textual decoding of AKI-related cert fields.
- **Risks/study notes:** Output-format-coupled; minor text changes can break test.

### `sources/security/gnutls/tests/cert-tests/alt-chain.sh`
- **Purpose:** Tests alternate trust chain verification at fixed time.
- **Important symbols/config:** `--attime 2017-5-10`, two CA roots (`old` expects fail rc=1, `new` expects pass rc=0), hostname verify.
- **Dependencies:** `common.sh`, `alt-chain*.pem`.
- **Integration role:** Confirms chain selection behavior with changing roots.
- **Risks/study notes:** `set -e` disabled; relies strictly on return codes.

### `sources/security/gnutls/tests/cert-tests/cert-critical.sh`
- **Purpose:** Ensures cert chains with unknown/critical extensions at different positions are rejected.
- **Important symbols/config:** `--verify-chain` at fixed attime, expects rc=1 for root/intermediate/end-entity variants.
- **Dependencies:** `common.sh`, `chain-with-critical-*.pem`.
- **Integration role:** Validates RFC-critical-extension enforcement.
- **Risks/study notes:** Same generic error message for all cases reduces triage precision.

### `sources/security/gnutls/tests/cert-tests/cert-non-digits-time.sh`
- **Purpose:** Reject cert whose time field contains non-digits.
- **Important symbols/config:** `--verify --load-ca-certificate ... --infile ...`, expected nonzero rc.
- **Dependencies:** `cert-with-non-digits-time*.pem`.
- **Integration role:** ASN.1/X.509 time parser strictness check.
- **Risks/study notes:** Command uses `${VALGRIND}"${CERTTOOL}"` (missing space) and may mis-execute when `VALGRIND` is set.

### `sources/security/gnutls/tests/cert-tests/cert-sanity.sh`
- **Purpose:** Reject structurally invalid X.509 certs.
- **Important symbols/config:** Loops over v1 unique-ID misuse, fractional time, zero-version; expects rc=1 from `-i`.
- **Dependencies:** four invalid fixture files.
- **Integration role:** Basic parser sanity negative tests.
- **Risks/study notes:** Pure return-code assertions; no error-string validation.

### `sources/security/gnutls/tests/cert-tests/cert-time.sh`
- **Purpose:** Reject invalid DER date components.
- **Important symbols/config:** `--inder -i` over invalid hour/min/sec/month/day vectors; expects failure.
- **Dependencies:** invalid-date-*.der fixtures.
- **Integration role:** Low-level ASN.1 date validation coverage.
- **Risks/study notes:** No differentiation of failure classes.

### `sources/security/gnutls/tests/cert-tests/certtool-crl-decoding.sh`
- **Purpose:** CRL decode/roundtrip checks, including long OIDs handling.
- **Important symbols/config:** `--crl-info`, `check_if_equal` ignoring warnings.
- **Dependencies:** `common.sh`, `crl-demo*.pem`.
- **Integration role:** CRL textual decode stability and parser robustness.
- **Risks/study notes:** Text-output coupled; long OID claim is inferred via fixtures/comments.

### `sources/security/gnutls/tests/cert-tests/certtool-ecdsa.sh`
- **Purpose:** ECDSA cert/pubkey parse + key generation/import.
- **Important symbols/config:** skips in FIPS mode; `--generate-privkey --ecdsa --pkcs8 --password ''`.
- **Dependencies:** `common.sh`, ECDSA cert/pubkey fixtures.
- **Integration role:** End-to-end ECDSA certtool flow coverage.
- **Risks/study notes:** Format stability assumptions in `check_if_equal`.

### `sources/security/gnutls/tests/cert-tests/certtool-eddsa.sh`
- **Purpose:** EdDSA parse/generate/verify/cert issuance chain tests.
- **Important symbols/config:** `ATTIME_VALID` depends on `ac_cv_sizeof_time_t`; tests self-signed and CA-signed generation, chain verify.
- **Dependencies:** `common.sh`, eddsa fixtures, `../../doc/credentials/x509/*`.
- **Integration role:** Full EdDSA lifecycle coverage and time_t portability handling.
- **Risks/study notes:** Comment says “Create an RSA-PSS private key” while actually creating EdDSA (comment drift).

### `sources/security/gnutls/tests/cert-tests/certtool-long-cn.sh`
- **Purpose:** Detect parser/memory issues on very long DN/CN.
- **Important symbols/config:** valgrind `--error-exitcode=3`; diff output to source cert text.
- **Dependencies:** `very-long-dn.pem`.
- **Integration role:** robustness against long subject fields.
- **Risks/study notes:** Relies on deterministic textual rendering.

### `sources/security/gnutls/tests/cert-tests/certtool-long-oids.sh`
- **Purpose:** Validate decoding of cert with very large OIDs.
- **Important symbols/config:** strips dynamic lines then diffs.
- **Dependencies:** `long-oids.pem`.
- **Integration role:** ASN.1 OID decoding regression guard.
- **Risks/study notes:** Removes `${TMPFILE2}` though never defined (harmless cleanup bug).

### `sources/security/gnutls/tests/cert-tests/certtool-rsa-oaep.sh`
- **Purpose:** Generate/import RSA-OAEP keys and issue RSA-OAEP certs for multiple hashes.
- **Important symbols/config:** hash loop (`sha256/384/512` with FIPS narrowing), checks cert info string for `RSA-OAEP`.
- **Dependencies:** `common.sh`, CA fixtures in `doc/credentials`, template `template-encryption-only.tmpl`.
- **Integration role:** Newer RSA-OAEP key-type support regression test.
- **Risks/study notes:** On grep failure prints `${TMPFILE}` though undefined.

### `sources/security/gnutls/tests/cert-tests/certtool-rsa-pss.sh`
- **Purpose:** Broad RSA-PSS key/cert/signature behavior tests, including conversion to RSA.
- **Important symbols/config:** keygen with hash variants, key-type mismatch negative test, `--sign-params rsa-pss`, `--to-rsa`, self-verify.
- **Dependencies:** templates, `doc/credentials`, fixture keys/certs.
- **Integration role:** Central RSA-PSS behavior and compatibility coverage.
- **Risks/study notes:** Bug: `if test "$j" != "$j"` is always false, so mismatched-parameter negative check is effectively dead.

### `sources/security/gnutls/tests/cert-tests/certtool-subca.sh`
- **Purpose:** Reproducer for issue #767 around key usage flags in generated CA/sub-CA certs.
- **Important symbols/config:** inline templates; checks root CA does **not** have Digital Signature unless requested; sub-CA does.
- **Dependencies:** `common.sh`, runtime-generated files.
- **Integration role:** Behavioral regression lock for key-usage propagation.
- **Risks/study notes:** Mixes stdout/stderr parsing; sensitive to output wording.

### `sources/security/gnutls/tests/cert-tests/certtool-utf8.sh`
- **Purpose:** Ensure invalid UTF-8 cert parsing doesn’t trigger valgrind memory faults.
- **Important symbols/config:** only active when `VALGRIND` set; expects not to hit rc=3.
- **Dependencies:** `cert-invalid-utf8.der`.
- **Integration role:** Memory-safety-focused negative test.
- **Risks/study notes:** Without valgrind, script becomes a no-op pass.

### `sources/security/gnutls/tests/cert-tests/certtool-verify-profiles.sh`
- **Purpose:** Verify `--verify-profile=medium` rejects 512-bit chain components.
- **Important symbols/config:** three chains (weak leaf/subca/ca) each expected rc=1.
- **Dependencies:** `common.sh`, `chain-512-*.pem`.
- **Integration role:** Security profile policy enforcement test.
- **Risks/study notes:** Only tests one profile (`medium`).

### `sources/security/gnutls/tests/cert-tests/certtool.sh`
- **Purpose:** General certtool smoke/regression suite (PKCS#8 prompt behavior, key-id, fingerprints, DER output, chain verify).
- **Important symbols/config:** `DISABLE_BASH_TESTS` skip, optional `setsid` interactive passphrase check, fixed hash expectations.
- **Dependencies:** templates, cert fixtures, `common.sh`.
- **Integration role:** Broad CLI contract test for frequently used commands.
- **Risks/study notes:** Heavily output-format dependent; environment-specific interactivity can be flaky.

### `sources/security/gnutls/tests/cert-tests/crl.sh`
- **Purpose:** Comprehensive CRL generation/info/appending/date/number/verification tests.
- **Important symbols/config:** template-driven CRL fields, `--no-text` PEM-only checks, decimal/hex/default CRL numbers, 64-bit `time_t` branch.
- **Dependencies:** `common.sh`, multiple cert/CRL fixtures.
- **Integration role:** Main CRL functional and parser validation coverage.
- **Risks/study notes:** Long script with many assertions; failures can cascade if temp artifacts stale.

### `sources/security/gnutls/tests/cert-tests/crq.sh`
- **Purpose:** CSR decode, generation, extension-handling, and cert-from-CSR behavior tests.
- **Important symbols/config:** invalid DER CSR handling, `--no-text` checks, `honor_crq_extensions` paths, long DNS CSR, explicit extensions.
- **Dependencies:** templates, fixtures, `common.sh`, `doc/credentials`.
- **Integration role:** End-to-end request workflow regression suite.
- **Risks/study notes:** Multiple diff baselines; high sensitivity to textual emission changes.

### `sources/security/gnutls/tests/cert-tests/dane.sh`
- **Purpose:** `danetool` TLSA RR generation deterministic output check.
- **Important symbols/config:** `--tlsa-rr --load-certificate ... --host`.
- **Dependencies:** `danetool`, `dane-test.rr`.
- **Integration role:** DANE feature sanity in cert-tests umbrella.
- **Risks/study notes:** Exact text diff may break on output formatting tweaks.

### `sources/security/gnutls/tests/cert-tests/dsa.sh`
- **Purpose:** Runtime TLS interoperability tests across DSA key sizes and TLS versions using `gnutls-serv/cli`.
- **Important symbols/config:** gated by `ENABLE_DSA`, launches servers with explicit priority strings, expected success/failure matrix.
- **Dependencies:** `common.sh` helpers (`GETPORT`, `launch_server`, `wait_server`, `fail`), DSA cert/key fixtures.
- **Integration role:** Verifies negotiated signature/key-size policy behavior, not just static parsing.
- **Risks/study notes:** Network/process timing flakiness; commented-out scenarios indicate historical policy shifts.

### `sources/security/gnutls/tests/cert-tests/ecdsa.sh`
- **Purpose:** ECDSA CA/subCA/leaf generation and chain verification; bad key detection.
- **Important symbols/config:** generated templates, mixed SHA hashes, final `-k` validation on known bad key.
- **Dependencies:** `certtool`, fixture `bad-key.pem`.
- **Integration role:** Crypto algorithm functional chain test.
- **Risks/study notes:** Minimal environment guarding; no valgrind path here.

### `sources/security/gnutls/tests/cert-tests/email.sh`
- **Purpose:** Email identity verification behavior across cert chains and SAN/DN edge cases.
- **Important symbols/config:** `-e --verify-email`, expected pass/fail matrix incl. oversized SAN regression (#1825).
- **Dependencies:** `email-certs/*`.
- **Integration role:** X.509 email name matching policy test.
- **Risks/study notes:** `DIFF` variable assignment appears malformed (`DIFF=$"{...}"`) but unused.

### `sources/security/gnutls/tests/cert-tests/gost.sh`
- **Purpose:** GOST key/cert generation, chain verification, parse roundtrip, and cert verification.
- **Important symbols/config:** skips in FIPS mode; tests multiple curves/key types.
- **Dependencies:** GOST fixtures and `certtool` GOST support.
- **Integration role:** Regional algorithm support coverage.
- **Risks/study notes:** Feature availability dependent; curve support mismatches can cause environment-specific skips/fails.

### `sources/security/gnutls/tests/cert-tests/illegal-rsa.sh`
- **Purpose:** Reject malformed RSA/PKCS#8/RSA-PSS keys and illegal parameter generation.
- **Important symbols/config:** expected rc=1 for illegal imports/generation; sanity positive for valid salt-size.
- **Dependencies:** illegal key fixtures.
- **Integration role:** Key-parameter validation hardening test.
- **Risks/study notes:** No output-content checks, return code only.

### `sources/security/gnutls/tests/cert-tests/inhibit-anypolicy.sh`
- **Purpose:** Generate cert with inhibit-anypolicy extension and ensure verification still succeeds (unsupported extension handling path).
- **Important symbols/config:** compares generated CA to golden; then verify-chain expected success.
- **Dependencies:** template `inhibit-anypolicy.tmpl`, keys, `common.sh`.
- **Integration role:** Policy-extension compatibility regression.
- **Risks/study notes:** Comment explicitly states unsupported verification semantics; behavior is deliberate.

### `sources/security/gnutls/tests/cert-tests/invalid-sig.sh`
- **Purpose:** Reject multiple signature-structure mismatch cases, including CVE-2019-3829 regression.
- **Important symbols/config:** expects nonzero for invalid-sig{1..5}, expects exact rc=1 for CVE case.
- **Dependencies:** invalid-sig fixtures, `common.sh`.
- **Integration role:** Signature validation robustness/security regression.
- **Risks/study notes:** Exact rc expectation may vary if internals change error mapping.

### `sources/security/gnutls/tests/cert-tests/key-id.sh`
- **Purpose:** Verify SKI/AKI propagation and key-id extraction on cert issuance.
- **Important symbols/config:** dynamic template + `eval` command build; searches emitted cert info for expected hash.
- **Dependencies:** `ca-weird-keyid.pem`, key fixtures.
- **Integration role:** key identifier generation/consumption behavior.
- **Risks/study notes:** Uses `eval` with interpolated params; fragile but controlled here.

### `sources/security/gnutls/tests/cert-tests/key-invalid.sh`
- **Purpose:** Bulk negative tests for malformed key DER blobs.
- **Important symbols/config:** loops `key-invalid*.der`, expects rc=1 each, accumulates `ret`.
- **Dependencies:** invalid key fixtures.
- **Integration role:** Parser rejection corpus runner.
- **Risks/study notes:** Prints progress logs useful for pinpointing failing vector.

### `sources/security/gnutls/tests/cert-tests/krb5-test.sh`
- **Purpose:** Kerberos principal SAN generation/validation and negative-length/form tests.
- **Important symbols/config:** compares generated cert with baseline; negative templates expected rc=1.
- **Dependencies:** `common.sh`, `template-krb5name*.tmpl/pem`.
- **Integration role:** otherName/KRB5 extension handling regression.
- **Risks/study notes:** Valgrind option manipulation mid-script is subtle and easy to regress.

### `sources/security/gnutls/tests/cert-tests/md5-test.sh`
- **Purpose:** Ensure MD5-signed chain fails by default but passes with `--verify-allow-broken`.
- **Important symbols/config:** fixed attime, two verification modes.
- **Dependencies:** `chain-md5.pem`, `common.sh`.
- **Integration role:** Legacy-algorithm policy enforcement.
- **Risks/study notes:** Depends on explicit “broken algorithm” policy remaining consistent.

### `sources/security/gnutls/tests/cert-tests/mldsa.sh`
- **Purpose:** ML-DSA (44/65/87) generation, chain verification, key format roundtrip, and inconsistency rejection tests.
- **Important symbols/config:** feature-detect via `gnutls-cli --list`; tests `seed/expanded/both` formats, `--key-format`, and inconsistent key vectors.
- **Dependencies:** `common.sh`, ML-DSA fixtures, CLI and certtool support.
- **Integration role:** PQC certificate/key support regression suite.
- **Risks/study notes:** `for format in seed expanded both` but `case` uses `expandedKey` branch (likely dead path mismatch).

### `sources/security/gnutls/tests/cert-tests/name-constraints.sh`
- **Purpose:** Name-constraints verification and decode stability checks.
- **Important symbols/config:** verifies one chain with `--verify-allow-broken`; parses second cert and diffs ignoring warnings.
- **Dependencies:** `common.sh`, `name-constraints-ip*.pem`.
- **Integration role:** Name constraints parser/verification coverage.
- **Risks/study notes:** “allow-broken” may mask some policy strictness changes.

### `sources/security/gnutls/tests/cert-tests/othername-test.sh`
- **Purpose:** Validate self-signed cert generation for generic otherName and XMPP otherName templates.
- **Important symbols/config:** diff against two golden PEM outputs.
- **Dependencies:** templates and golden certs.
- **Integration role:** SAN otherName encoding regression guard.
- **Risks/study notes:** deterministic output dependency.

### `sources/security/gnutls/tests/cert-tests/pathlen.sh`
- **Purpose:** Verify pathLen/CA extension rendering behavior for edge certs.
- **Important symbols/config:** `--certificate-info` + filtered diffs for two fixtures.
- **Dependencies:** `ca-no-pathlen.pem`, `no-ca-or-pathlen.pem`.
- **Integration role:** Extension decode and textual presentation coverage.
- **Risks/study notes:** Only one of two rc values gates cleanup path.

### `sources/security/gnutls/tests/cert-tests/pem-decoding.sh`
- **Purpose:** Broad PEM decode regression tests (spacing, BMPString, complex SAN/otherName, GOST, multi-value DN, `--no-text` modes).
- **Important symbols/config:** heavy use of `check_if_equal` and PEM-only regex checks.
- **Dependencies:** `common.sh`, many cert fixtures, `ENABLE_GOST`.
- **Integration role:** Core parser + output-mode contract test.
- **Risks/study notes:** High coupling to exact textual output lines.

### `sources/security/gnutls/tests/cert-tests/pkcs1-pad.sh`
- **Purpose:** Verify rejection of historical PKCS#1 padding forgery classes and broken certs.
- **Important symbols/config:** compares counts of “Verified.”/“Not verified.” across known vectors.
- **Dependencies:** PKCS1 pad fixture chains.
- **Integration role:** Legacy signature-validation security regression.
- **Risks/study notes:** `EXPECT3` referenced but undefined in message path (non-fatal unless branch hit).

### `sources/security/gnutls/tests/cert-tests/pkcs12-corner-cases.sh`
- **Purpose:** Crash-resilience/fuzz-corpus checks for PKCS#12 parsing.
- **Important symbols/config:** accepts rc 0 or 1 for malformed corpus; validates one `.out` baseline via `check_if_equal`.
- **Dependencies:** `common.sh`, oss-fuzz and keyfile corpus fixtures.
- **Integration role:** robustness and memory-safety guardrail.
- **Risks/study notes:** Semantics intentionally loose (focus on no-crash).

### `sources/security/gnutls/tests/cert-tests/pkcs12-encode.sh`
- **Purpose:** PKCS#12 encode/decode tests with key/cert/CA and CRL combination.
- **Important symbols/config:** tests `--outder/--inder`, `--outraw/--inraw`, presence of expected PEM blocks.
- **Dependencies:** cert fixtures, CRL fixture.
- **Integration role:** serialization interoperability checks.
- **Risks/study notes:** exits with `${ret}` though `ret` is never set (likely shell expands empty/0 behavior dependent).

### `sources/security/gnutls/tests/cert-tests/pkcs12-gost.sh`
- **Purpose:** PKCS#12 GOST decode of known vectors and encode/decode with GOST cipher/hash.
- **Important symbols/config:** UTF-8 passwords; FIPS skip.
- **Dependencies:** GOST P12 fixtures and cert fixtures.
- **Integration role:** GOST PKCS#12 interoperability coverage.
- **Risks/study notes:** Command-line UTF-8 portability caveat (not for Windows).

### `sources/security/gnutls/tests/cert-tests/pkcs12-pbmac1.sh`
- **Purpose:** PBMAC1 PKCS#12 decode positive/negative vectors and encode path.
- **Important symbols/config:** `GOOD`/`BAD` lists; optional FIPS check that default encoding uses PBMAC1.
- **Dependencies:** PBMAC1 fixtures, `common.sh`.
- **Integration role:** MAC integrity policy and parsing enforcement.
- **Risks/study notes:** `BAD` includes `truncated-len` vector not shown in `EXTRA_DIST` snippet (possible fixture drift).

### `sources/security/gnutls/tests/cert-tests/pkcs12-utf8.sh`
- **Purpose:** PKCS#12 UTF-8 password decode and encode/decode.
- **Important symbols/config:** Greek passwords; comments note shell/Windows limitations.
- **Dependencies:** UTF-8 P12 fixtures and cert fixtures.
- **Integration role:** internationalized password handling.
- **Risks/study notes:** Locale/shell behavior can affect stability.

### `sources/security/gnutls/tests/cert-tests/pkcs12.sh`
- **Purpose:** Main PKCS#12 decode/encode suite across many ciphers/edge files plus info-format expectations.
- **Important symbols/config:** `PKCS12_ITER_COUNT` injected into expected output; `--no-text` PEM checks; null-password path.
- **Dependencies:** `common.sh`, many P12 fixtures, cert fixtures.
- **Integration role:** canonical PKCS#12 compatibility and output contract test.
- **Risks/study notes:** Strict text comparison for info sections may fail with benign formatting shifts.

### `sources/security/gnutls/tests/cert-tests/pkcs7-broken-sigs.sh`
- **Purpose:** MD5 PKCS#7 signing allowed, but verification should fail unless `--verify-allow-broken`.
- **Important symbols/config:** attime chosen by `time_t` width.
- **Dependencies:** RSA cert/key in `doc/credentials`, detached content fixture.
- **Integration role:** broken-signature policy behavior in PKCS#7 path.
- **Risks/study notes:** relies on exact return-code semantics for “broken algo”.

### `sources/security/gnutls/tests/cert-tests/pkcs7-cat.sh`
- **Purpose:** Verify specific PKCS#7 sample with custom CA under allow-broken.
- **Important symbols/config:** `--verify-allow-broken --inder --p7-verify`.
- **Dependencies:** `pkcs7-cat.p7`, `pkcs7-cat-ca.pem`, `common.sh`.
- **Integration role:** targeted interop/regression sample.
- **Risks/study notes:** Single-case coverage.

### `sources/security/gnutls/tests/cert-tests/pkcs7-constraints.sh`
- **Purpose:** PKCS#7 signing and verification with CA trust + key purpose/date constraints.
- **Important symbols/config:** verifies purpose OID pass/fail matrix and validity date checks.
- **Dependencies:** code-signing cert/CA fixtures, detached data.
- **Integration role:** purpose/validity enforcement in S/MIME/PKCS#7 verify engine.
- **Risks/study notes:** hard-coded OIDs and dates; policy changes can require fixture refresh.

### `sources/security/gnutls/tests/cert-tests/pkcs7-constraints2.sh`
- **Purpose:** Similar to constraints test but uses signer cert directly (no CA chain build).
- **Important symbols/config:** same purpose/date matrix using `--load-certificate`.
- **Dependencies:** code-signing cert fixture.
- **Integration role:** validates direct-cert verification code path constraints.
- **Risks/study notes:** near-duplicate of previous script; maintenance drift risk.

### `sources/security/gnutls/tests/cert-tests/pkcs7-eddsa.sh`
- **Purpose:** PKCS#7 EdDSA verify/sign/show-data/signing-time checks.
- **Important symbols/config:** validates embedded data extraction and attribute presence.
- **Dependencies:** ed25519 key/cert fixtures, detached payload, `common.sh`.
- **Integration role:** EdDSA path in PKCS#7 functionality.
- **Risks/study notes:** One pipeline line appears malformed (`grep "Signing time:" "${OUTFILE}"`) and likely doesn’t test intended stream.

### `sources/security/gnutls/tests/cert-tests/pkcs7-list-sign.sh`
- **Purpose:** PKCS#7 signing with embedded certificate list and chain verification.
- **Important symbols/config:** verifies against root CA and checks detached payload extraction.
- **Dependencies:** chain cert/key fixtures, detached data.
- **Integration role:** cert-list signer chain handling in PKCS#7.
- **Risks/study notes:** No attime override; depends on fixture validity windows.

### `sources/security/gnutls/tests/cert-tests/pkcs7.sh`
- **Purpose:** Comprehensive PKCS#7 decode/verify/generate/sign/detached/BER/GOST/RSA-PSS tests.
- **Important symbols/config:** `ATTIME_VALID` by `time_t`, `ENABLE_GOST` gating, `--no-text` checks, purpose checks, broken-algo behavior.
- **Dependencies:** large P7 fixture set, `doc/credentials`, `common.sh`.
- **Integration role:** primary PKCS#7 regression suite.
- **Risks/study notes:** Very broad script; includes some fragile text-grep checks and potential command typo patterns similar to pkcs7-eddsa.

### `sources/security/gnutls/tests/cert-tests/pkcs8-decode.sh`
- **Purpose:** Decode multiple PKCS#8 encryption schemes and validate OpenSSL-generated p8 text outputs.
- **Important symbols/config:** skips in FIPS mode; uses `--p8-info` and diffs against `.txt` expectations.
- **Dependencies:** p8 fixtures and expected text files.
- **Integration role:** PKCS#8 decoding interoperability.
- **Risks/study notes:** includes `der-key-PBE-SHA1-DES.p8` reference; fixture availability should be verified.

### `sources/security/gnutls/tests/cert-tests/pkcs8-eddsa.sh`
- **Purpose:** EdDSA PKCS#8 decode and text output comparison.
- **Important symbols/config:** `--key-info --pkcs8 --password ""` and diff to `.txt`.
- **Dependencies:** `pkcs8-eddsa.pem` + expected `.txt`.
- **Integration role:** PKCS#8 EdDSA format support check.
- **Risks/study notes:** FIPS skip behavior consistent with other PKCS#8 scripts.

### `sources/security/gnutls/tests/cert-tests/pkcs8-gost.sh`
- **Purpose:** GOST PKCS#8 decode for several key/encryption variants and text baseline compare.
- **Important symbols/config:** `--pkcs-cipher none`, UTF-8 passwords, aggregate `ret`.
- **Dependencies:** GOST p8 fixtures and `.txt` outputs.
- **Integration role:** GOST PKCS#8 interop coverage.
- **Risks/study notes:** One curve variant intentionally unsupported (documented in comment).

### `sources/security/gnutls/tests/cert-tests/pkcs8-invalid.sh`
- **Purpose:** Ensure malformed PKCS#8 DER vectors are rejected.
- **Important symbols/config:** expects rc=1 for each invalid case.
- **Dependencies:** `pkcs8-invalid{1..10}.der`.
- **Integration role:** parser hardening negative corpus.
- **Risks/study notes:** Immediate exit on first unexpected rc; less aggregate diagnostics.

### `sources/security/gnutls/tests/cert-tests/pkcs8.sh`
- **Purpose:** PKCS#8 encode/decode behavior for password/empty/null password and ECC key cases.
- **Important symbols/config:** checks PEM header type transitions (`ENCRYPTED PRIVATE KEY` vs `PRIVATE KEY`).
- **Dependencies:** key fixtures including ECC/OpenSSL-generated p8 files.
- **Integration role:** user-facing key conversion semantics.
- **Risks/study notes:** Assumes exact header behavior for empty password encoding.

### `sources/security/gnutls/tests/cert-tests/privkey-import.sh`
- **Purpose:** Import private keys with formatting variations and verify `--no-text` output purity.
- **Important symbols/config:** loops over `privkey{1..3}.pem`, PEM-only regex on output.
- **Dependencies:** private key fixtures.
- **Integration role:** private key parser tolerance and output mode checks.
- **Risks/study notes:** Limited to import success, not cryptographic correctness.

### `sources/security/gnutls/tests/cert-tests/provable-dh-default.sh`
- **Purpose:** Generate provable DH params with default seed and verify them.
- **Important symbols/config:** gated by `ENABLE_DSA`; uses `--generate-dh-params --provable` and verify command.
- **Dependencies:** certtool provable-parameter support.
- **Integration role:** default provable parameter generation path.
- **Risks/study notes:** Computationally heavier test; can be slow.

### `sources/security/gnutls/tests/cert-tests/provable-dh.sh`
- **Purpose:** Generate 2048-bit provable DH params with known seed and verify with/without seed.
- **Important symbols/config:** seed differs in FIPS mode; parallel verification jobs.
- **Dependencies:** certtool, FIPS env.
- **Integration role:** determinism + verification of provable DH construction.
- **Risks/study notes:** `DSAFILE` variable set but unused (minor script drift).

### `sources/security/gnutls/tests/cert-tests/provable-privkey-dsa2048.sh`
- **Purpose:** Generate and verify 2048-bit provable DSA key.
- **Important symbols/config:** uses `$SEED` but does not define it locally.
- **Dependencies:** external environment may need to provide `SEED`.
- **Integration role:** DSA provable key generation regression.
- **Risks/study notes:** Undefined `SEED` is a likely latent bug/non-determinism source.

### `sources/security/gnutls/tests/cert-tests/provable-privkey-gen-default.sh`
- **Purpose:** Generate default provable private key with fixed seed.
- **Important symbols/config:** no verification step, generation-only sanity check.
- **Dependencies:** certtool provable feature.
- **Integration role:** quick default-path smoke test.
- **Risks/study notes:** Limited assertion strength (does not verify generated key).

### `sources/security/gnutls/tests/cert-tests/provable-privkey-rsa2048.sh`
- **Purpose:** Generate 2048-bit provable RSA key and verify with/without explicit seed.
- **Important symbols/config:** parallel verify jobs, fixed seed.
- **Dependencies:** certtool provable feature.
- **Integration role:** deterministic RSA provable key support.
- **Risks/study notes:** Parallel job handling is correct but failure messaging is generic.

### `sources/security/gnutls/tests/cert-tests/provable-privkey.sh`
- **Purpose:** Verify pre-generated provable RSA/DSA keys, negative wrong-seed tests, and parameter persistence after re-import.
- **Important symbols/config:** FIPS/non-FIPS seed/fixture branches; pipeline re-import grep for seed/hash metadata.
- **Dependencies:** provable key fixtures.
- **Integration role:** strongest regression suite for provable-key metadata integrity.
- **Risks/study notes:** Heavy dependence on textual key-info format.

### `sources/security/gnutls/tests/cert-tests/reject-invalid-time.sh`
- **Purpose:** In strict mode, reject OpenSSL invalid time format cert.
- **Important symbols/config:** requires `pkg-config` and `libtasn1 >= 4.12`.
- **Dependencies:** `openssl-invalid-time-format.pem`, build-time libtasn1 version.
- **Integration role:** strict DER-time policy branch.
- **Risks/study notes:** Environment/version gating can skip silently (exit 77).

### `sources/security/gnutls/tests/cert-tests/reject-negative-serial.sh`
- **Purpose:** Ensure negative serial number generation is rejected.
- **Important symbols/config:** uses `template-negative-serial.tmpl`; expects nonzero rc.
- **Dependencies:** `doc/credentials` RSA CA key/cert.
- **Integration role:** certificate serial validation policy check.
- **Risks/study notes:** Defines unused `SERIAL_NUMBER`, `OUTFILE`.

### `sources/security/gnutls/tests/cert-tests/rsa-pss-pad.sh`
- **Purpose:** Generate self-signed RSA-PSS certs (sha256/384/512) and verify them.
- **Important symbols/config:** optional golden diffs if fixture exists, then self-verify at later attime.
- **Dependencies:** `privkey1.pem`, template, optional `template-rsa-*.pem`.
- **Integration role:** RSA-PSS signing/verification sanity.
- **Risks/study notes:** Mixed behavior depending on fixture presence.

### `sources/security/gnutls/tests/cert-tests/sha2-dsa-test.sh`
- **Purpose:** Build DSA CA/subCA/leaf chain with SHA-2 signatures and verify chain.
- **Important symbols/config:** gated by `ENABLE_DSA`; uses fixed DSA keys.
- **Dependencies:** DSA key fixtures.
- **Integration role:** SHA-2 + DSA chain compatibility test.
- **Risks/study notes:** No valgrind or output-diff checks, functional only.

### `sources/security/gnutls/tests/cert-tests/sha2-test.sh`
- **Purpose:** Build RSA hierarchy with SHA512/384/256 signatures and verify full chain.
- **Important symbols/config:** asserts `grep -c Verified == 4`.
- **Dependencies:** key-ca/subca/subsubca/user fixtures.
- **Integration role:** multi-level SHA-2 signature interoperability test.
- **Risks/study notes:** Text count-based assertion can break if output wording changes.

### `sources/security/gnutls/tests/cert-tests/sha3-test.sh`
- **Purpose:** SHA3 signature generation/verification for RSA and ECDSA certs.
- **Important symbols/config:** loops hashes `sha3-224/256/384/512`; optional baseline diff for RSA.
- **Dependencies:** RSA and ECC template keys.
- **Integration role:** SHA3 algorithm support coverage.
- **Risks/study notes:** Assumes SHA3 availability in linked crypto backend.

### `sources/security/gnutls/tests/cert-tests/smime.sh`
- **Purpose:** Convert S/MIME to PKCS#7 and verify signature.
- **Important symbols/config:** `--smime-to-p7`, then `--p7-verify`.
- **Dependencies:** `pkcs7.smime`, RSA cert fixture.
- **Integration role:** S/MIME conversion compatibility check.
- **Risks/study notes:** Typo `${VAGRLIND}` likely bypasses valgrind wrapper and may fail if unset under strict shell setups.

### `sources/security/gnutls/tests/cert-tests/suppressions.valgrind`
- **Purpose:** Valgrind suppression rules for known non-actionable warnings in dependencies (e.g., IDNA/loader paths).
- **Important symbols/config:** suppression blocks for `Memcheck:Addr4` and conditional jump in loader.
- **Dependencies:** valgrind tooling.
- **Integration role:** Reduces false positives in memory-check runs.
- **Risks/study notes:** Placeholder-style suppression names; may need refresh when stack traces shift.

### `sources/security/gnutls/tests/cert-tests/template-exts-test.sh`
- **Purpose:** Cert/CSR generation with arbitrary and critical extensions; compare with goldens.
- **Important symbols/config:** tests `arb-extensions.tmpl` and `crit-extensions.tmpl`.
- **Dependencies:** templates and baseline PEM/CSR fixtures, `common.sh`.
- **Integration role:** extension-template parser and emitter regression coverage.
- **Risks/study notes:** stdout/stderr suppression commented; noisy logs may vary.

### `sources/security/gnutls/tests/cert-tests/template-policy-test.sh`
- **Purpose:** Generate self-signed cert with simple policy extension and diff to baseline.
- **Important symbols/config:** `simple-policy.tmpl` -> `simple-policy.pem`.
- **Dependencies:** template/key fixture, `common.sh`.
- **Integration role:** policy-extension generation regression.
- **Risks/study notes:** Single-case, output-diff dependent.

### `sources/security/gnutls/tests/cert-tests/template-test.sh`
- **Purpose:** Large template-generation suite covering UTF-8 DN, overflow dates, explicit dates, name constraints, generalizedTime, unique IDs, long DNS, long serial, and “too many othernames”.
- **Important symbols/config:** behavior branches by `ac_cv_sizeof_time_t`; many baseline diffs; includes self-signed and CA-signed generation.
- **Dependencies:** many template and data fixtures, `common.sh`, `doc/credentials`.
- **Integration role:** canonical template engine regression suite.
- **Risks/study notes:** Very broad and format-sensitive; key script for understanding intended certtool template semantics.

### `sources/security/gnutls/tests/cert-tests/tlsfeature-test.sh`
- **Purpose:** TLS Feature extension generation/printing for certs and CSRs, plus CSR->cert propagation.
- **Important symbols/config:** checks for feature IDs `17` and `Status Request(5)`.
- **Dependencies:** tlsfeature templates and baseline fixtures, `common.sh`.
- **Integration role:** OCSP Must-Staple/TLS feature extension coverage.
- **Risks/study notes:** Grep-based textual checks may be brittle to output formatting.

### `sources/security/gnutls/tests/cert-tests/tolerate-invalid-time.sh`
- **Purpose:** In compatibility mode, accept OpenSSL invalid time format cert.
- **Important symbols/config:** same `pkg-config`/libtasn1 gating as strict variant; expects rc=0.
- **Dependencies:** `openssl-invalid-time-format.pem`.
- **Integration role:** tests non-strict parsing branch.
- **Risks/study notes:** Error message says “was not rejected” though branch checks nonzero rc (message wording inconsistent with tolerant intent).

### `sources/security/gnutls/tests/cert-tests/x25519-and-x448.sh`
- **Purpose:** Build Ed25519/Ed448 CA chains issuing X25519/X448 end-entity certs; verify chains.
- **Important symbols/config:** loops `curve in 25519 448`, mixed signing and key-exchange key types.
- **Dependencies:** certtool support for ed*/x* key types.
- **Integration role:** modern Edwards/Montgomery key-type certificate workflow coverage.
- **Risks/study notes:** No feature detection; may fail on builds lacking algorithms.

### `sources/security/gnutls/tests/cert-tests/x509-duplicate-ext.sh`
- **Purpose:** Ensure cert with duplicate X.509 extensions is rejected with expected error text.
- **Important symbols/config:** expects nonzero return and grep for `Duplicate extension in`.
- **Dependencies:** `dup-exts.pem`.
- **Integration role:** strict extension uniqueness validation.
- **Risks/study notes:** Error-string dependency may break with message rewording.



