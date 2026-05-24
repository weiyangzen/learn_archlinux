# Research: sources/security/openssl/test/recipes/90-test_store_cases_data/garbage-pkcs12.p12

Source group: `group-027202-bffd3d234d70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/90-test_store_cases_data/garbage-pkcs12.p12`

- **Purpose**
  - Negative test corpus for PKCS#12 parsing in `90-test_store_cases.t`.
  - Used to verify `openssl storeutl` fails on malformed input *without* misleading wrong-password behavior.

- **Important symbols / configuration**
  - Invoked as: `openssl storeutl -passin pass:invalidapass garbage-pkcs12.p12`.
  - Test asserts command failure and checks stderr does **not** match `try_pkcs12:...:maybe wrong password`.
  - File is tiny (`44` bytes) and appears intentionally malformed/truncated (`xxd` ends mid-attribute bytes).

- **Dependencies**
  - OpenSSL CLI `storeutl` path.
  - PKCS#12 loader path (indirectly via store framework).
  - Perl harness in `90-test_store_cases.t`.

- **Integration role**
  - Guards error-classification correctness: malformed structure should not be reported as probable passphrase mismatch.
  - Helps prevent regressions in parser error mapping/user-facing diagnostics.

- **Risks**
  - Error-string coupling: if internal wording changes, regex-based assertion may become brittle.
  - Very small corpus may only exercise one malformed shape.

- **Study notes**
  - First bytes look ASN.1-like (`30 11 ...`) but payload is incomplete; this aligns with “garbage PKCS#12” intent.
  - Good candidate for pairing with additional malformed variants (length inconsistencies, invalid tag nesting) if coverage expansion is desired.

## FILE: `sources/security/openssl/test/recipes/90-test_store_cases_data/test-BER.p12`

- **Purpose**
  - Regression corpus for BER-encoded PKCS#12 using indefinite-length + EOC constructs.
  - Validates fix for OpenSSL 3.x behavior where only first object was returned from such files.

- **Important symbols / configuration**
  - Invoked as: `openssl storeutl -passin pass:12345 test-BER.p12`.
  - Expected output includes exact line: `Total found: 4`.
  - Test is skipped when:
    - `ec` is disabled (objects include EC keys).
    - `des` is disabled (content encrypted with `DES-EDE3-CBC`).

- **Dependencies**
  - `OSSL_STORE_load()` behavior (via CLI `storeutl`).
  - ASN.1 BER decoding support for indefinite/EOC forms.
  - Availability of EC and DES algorithms in build configuration.

- **Integration role**
  - Functional regression check in `90-test_store_cases.t` to ensure multi-object extraction from BER PKCS#12 works end-to-end through CLI/store APIs.
  - Protects against partial-parse regressions that silently drop objects.

- **Risks**
  - Coverage gated by build flags (`ec`, `des`): many hardened/minimal builds may skip this test entirely.
  - Assertion checks only final count (`4`), not object identities/types; some semantic regressions could pass if count remains unchanged.

- **Study notes**
  - Binary contains visible UTF-16-like text fragment `Docker_Playground_TLS`, likely metadata/friendly name within PKCS#12 bags.
  - Useful corpus for BER edge-case handling beyond standard DER-only inputs.

