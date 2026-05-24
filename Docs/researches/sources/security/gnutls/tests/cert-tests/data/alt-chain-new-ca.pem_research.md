# Research: sources/security/gnutls/tests/cert-tests/data/alt-chain-new-ca.pem

Source group: `group-026711-2e18f8c6ea49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `aes-128.p12`
- Purpose: PKCS#12 decoding fixture using AES-128-based protection.
- Important symbols/configuration: exercised in `cert-tests/pkcs12.sh` with `certtool --p12-info --inder --password "Red Hat Enterprise Linux 7.4"`.
- Dependencies: PKCS#12 parser, PBES/PBMAC handling, password decoding, DER input path.
- Integration role: compatibility regression input in the PKCS#12 decode loop (mixed legacy/modern `.p12` corpus).
- Risks: brittle against policy changes (cipher/FIPS restrictions), password handling regressions, ASN.1 decode hardening changes.
- Study notes: binary fixture (not human-diffable); behavior is validated by command exit status, not textual golden diff.

### `aki-cert.pem`
- Purpose: golden text+PEM fixture validating certificate-info rendering for AKI/SKI and extension formatting.
- Important symbols/configuration: includes Authority Key Identifier with `directoryName` + `serial`; also unknown extension dump behavior.
- Dependencies: X.509 extension parser and pretty-printer in `certtool`.
- Integration role: `cert-tests/aki.sh` runs `certtool --certificate-info` and diffs output back to this file (ignoring `Algorithm Security Level` and warning lines).
- Risks: output-format churn can break test despite semantic correctness.
- Study notes: also covers legacy algorithms/metadata formatting stability.

### `alt-chain-new-ca.pem`
- Purpose: “new” trust anchor for alternate-chain verification scenario.
- Important symbols/configuration: used as `NEW_CA_FILE` in `alt-chain.sh`.
- Dependencies: chain builder + time-based validation (`--attime "2017-5-10"`).
- Integration role: expected to validate `alt-chain.pem` successfully (`rc=0`) with hostname `www.google.com`.
- Risks: if chain/path-building policy changes, expected pass/fail split may flip.
- Study notes: paired strictly with `alt-chain-old-ca.pem` to test path selection outcomes.

### `alt-chain-old-ca.pem`
- Purpose: “old” trust anchor in the same alternate-chain scenario.
- Important symbols/configuration: used as `OLD_CA_FILE` in `alt-chain.sh`.
- Dependencies: same as above (path building + attime + hostname check).
- Integration role: expected to fail verification of `alt-chain.pem` (`rc=1`) at test attime.
- Risks: sensitive to verifier return-code conventions and trust/path heuristics.
- Study notes: fixture is intentionally valid-looking but mismatched for the chosen chain/time context.

### `alt-chain.pem`
- Purpose: chain input containing certs that can validate differently depending on chosen root.
- Important symbols/configuration: consumed with `certtool --verify --verify-hostname www.google.com --attime 2017-5-10`.
- Dependencies: hostname verification, chain construction, issuer selection.
- Integration role: core input in `alt-chain.sh`, tested against old/new CA files for opposite outcomes.
- Risks: test assumes deterministic chain resolution under given trust anchor.
- Study notes: good target for investigating alternate-path bugs/regressions.

### `arb-extensions.csr`
- Purpose: CSR fixture with many arbitrary/unknown extensions and mixed criticality.
- Important symbols/configuration: OIDs like `1.2.3.4`, very large OID arcs, critical/non-critical unknown extensions, plus standard KU/EKU/BC.
- Dependencies: CSR extension parser/encoder, unknown-extension round-trip behavior.
- Integration role: used by `template-exts-test.sh` and `crq.sh` for generation diff, then as input to certificate issuance tests with “ignore/honor/override request extensions”.
- Risks: parser limits on OID arcs/lengths can cause regressions or security issues.
- Study notes: this is a high-value fuzz-adjacent corpus for extension handling correctness.

### `arb-extensions.pem`
- Purpose: self-signed certificate counterpart for arbitrary extension template output.
- Important symbols/configuration: mirrors unusual extension set from `templates/arb-extensions.tmpl`.
- Dependencies: certificate generation pipeline and extension encoding order/rendering.
- Integration role: `template-exts-test.sh` generates a cert at fixed attime and diffs against this exact file.
- Risks: canonicalization/ordering/output-text changes can break strict diff tests.
- Study notes: anchors deterministic output for nonstandard extension emission.

### `attribute-leak-1.pub`
- Purpose: tiny binary public-key-like blob likely intended for malformed-input robustness testing.
- Important symbols/configuration: raw bytes (`\x80@\x00\x01\x00`-like minimal payload).
- Dependencies: unknown from current tree context.
- Integration role: no direct references found in `sources/security/gnutls/tests` scripts/C tests in this checkout.
- Risks: orphaned fixture may indicate dead test coverage or missing linkage.
- Study notes: treat as “latent regression corpus”; confirm historical or external harness usage before removal.

### `bad-key.pem`
- Purpose: intentionally inconsistent EC private key fixture (metadata vs encoded key mismatch).
- Important symbols/configuration: human-readable block shows one private scalar while PEM body encodes another key pair.
- Dependencies: EC key consistency validation in `certtool -k`.
- Integration role: `cert-tests/ecdsa.sh` expects `certtool -k < bad-key.pem` to emit “validation failed”.
- Risks: if key validation is weakened, this test catches silent acceptance of malformed keys.
- Study notes: negative test for parser/validator strictness, not for successful cryptographic ops.

### `bmpstring.pem`
- Purpose: fixture ensuring BMPString/Unicode DN and extension text are decoded and re-rendered consistently.
- Important symbols/configuration: cert-info textual preface + PEM body used as golden output.
- Dependencies: ASN.1 string type decoding and printable output stability.
- Integration role: `pem-decoding.sh` runs `certtool --certificate-info` and `check_if_equal` against this file (ignoring security-level line).
- Risks: locale/text normalization/output formatting drift can cause false failures.
- Study notes: useful for catching regressions in non-ASCII name handling.

### `ca-certs.pem`
- Purpose: large CA bundle corpus used as trust/revocation input across tests.
- Important symbols/configuration: exported globally as `CAFILE` in `tests/Makefile.am`; also directly loaded in CRL generation tests.
- Dependencies: PEM multi-cert loading, trust-store parsing, CRL tooling.
- Integration role: in `crl.sh`, loaded via `--load-certificate` to populate revocation entries; in `mini-x509-cas.c`, default CA list for long-CA-list handshake behavior.
- Risks: bundle content changes can alter counts/behavior (e.g., revoked cert count expectations).
- Study notes: doubles as scale/performance corpus for certificate list handling.

### `ca-crl-invalid.crl`
- Purpose: negative CRL verification fixture.
- Important symbols/configuration: tested with `certtool --verify-crl --infile ... --load-ca-certificate data/ca-crl-invalid.pem`.
- Dependencies: CRL signature validation + issuer key usage checks.
- Integration role: `crl.sh` expects verification failure specifically because issuer cert lacks `cRLSign` key usage.
- Risks: verifier policy regressions (too permissive or wrong KU enforcement) are detected here.
- Study notes: complements `ca-crl-valid.crl` positive path; together they define KU enforcement boundary.

