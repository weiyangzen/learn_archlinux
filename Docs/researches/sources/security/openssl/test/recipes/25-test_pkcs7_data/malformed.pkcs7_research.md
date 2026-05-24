# Research: sources/security/openssl/test/recipes/25-test_pkcs7_data/malformed.pkcs7

Source group: `group-027156-c3a0f96d310b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/25-test_pkcs7_data/grfc.out`

- Purpose: Golden-output fixture for `25-test_pkcs7.t`; test compares generated `openssl pkcs7 -print_certs -quiet` output against this exact PEM text (`cmp_text(...) == 0`).
- Important symbols/configuration:
  - PEM block type: `-----BEGIN CERTIFICATE-----` (single X.509 cert).
  - Subject/issuer are identical (self-issued/self-signed profile in this fixture).
  - Validity: `2013-03-12` to `2028-03-12`.
  - Algorithms shown by OpenSSL: GOST R 34.10-2001 public key, GOST R 34.11-94 with GOST R 34.10-2001 signature.
  - Includes key usage/basic constraints/certificate policy extensions in printed cert text path.
- Dependencies:
  - Produced indirectly from `test/certs/grfc.pem` via `openssl crl2pkcs7 -nocrl -certfile ...` then `openssl pkcs7 -print_certs -quiet`.
  - Relies on stable OpenSSL text output formatting for certificate PEM emission and ordering.
- Integration role:
  - Acts as the expected result for output determinism in PKCS7 certificate extraction flow in `25-test_pkcs7.t` (lines around `$out = "grfc.out"` and `cmp_text` check).
- Risks:
  - Brittle to output-format changes (line wrapping/order/PEM serialization differences).
  - Non-ASCII DN components (Russian attributes) can be sensitive to encoding/display/toolchain differences.
  - Provider/algorithm availability (GOST handling) can affect reproducibility in some builds.
- Study notes:
  - If this fixture mismatches, inspect whether behavior changed or only serialization formatting changed.
  - Reproduce locally with the exact two-step CLI chain used by the test before updating fixture data.

## FILE: `sources/security/openssl/test/recipes/25-test_pkcs7_data/malformed.pkcs7`

- Purpose: Negative/robustness fixture fed directly to `openssl pkcs7 -in <file>` in `25-test_pkcs7.t`.
- Important symbols/configuration:
  - PEM block type: `-----BEGIN PKCS7-----`.
  - ASN.1 content is minimal: a SEQUENCE containing only OID `pkcs7-signedData` (no full SignedData structure payload).
- Dependencies:
  - Parsed by OpenSSL PKCS7 input handling and ASN.1 decoder paths.
- Integration role:
  - Used in a simple `ok(run(app(["openssl", "pkcs7", "-in", $malformed])))` assertion to ensure command-path stability on malformed/minimal input.
- Risks:
  - Test only checks process success/failure, not detailed diagnostics or strict structural validation.
  - Behavior may vary if parser strictness changes across OpenSSL versions/build options.
- Study notes:
  - Useful as a crash/regression sentinel rather than standards-conformance validation.
  - If behavior changes, capture stderr/return code expectations explicitly to make intent less ambiguous.

