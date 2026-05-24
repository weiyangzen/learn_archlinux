# Research: sources/security/openssl/test/recipes/15-test_dsaparam_data/invalid/p768_q160_too_small.pem

Source group: `group-027133-44e44993f1d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/recipes/15-test_dsaparam_data/invalid/p10240_q256_too_big.pem`
- **Purpose**: Negative test vector for DSA parameter validation. Filename indicates a `(L=10240, N=256)` style set where `p` is intentionally oversized for accepted policy in this test path.
- **Important symbols/config**: PEM block `BEGIN/END DSA PARAMETERS`; DER payload represents DSA params (`p`, `q`, `g`). The `too_big` suffix is the key semantic flag for expected rejection.
- **Dependencies**: Parsed through OpenSSL PEM/ASN.1 + DSA parameter-check logic, invoked by recipe `15-test_dsaparam` invalid-data cases.
- **Integration role**: Guards upper-bound checks on DSA domain parameter size and ensures failure paths are exercised (not just parse success).
- **Risks covered**: Prevents acceptance of out-of-policy huge parameters that can cause excessive CPU/memory use and policy bypass.
- **Study notes**: Use `openssl asn1parse -in ... -inform PEM` to inspect structure; compare behavior with valid vectors in sibling directories to confirm rejection reason is size-bound, not decode failure.

### `sources/security/openssl/test/recipes/15-test_dsaparam_data/invalid/p2048_q256_bad_q.pem`
- **Purpose**: Negative test vector for invalid `q` in an otherwise standard-looking `p2048/q256` profile.
- **Important symbols/config**: Same DSA PEM container; defect tag is `bad_q`, implying `q` fails DSA domain constraints (e.g., arithmetic/primality/relationship checks), not just formatting.
- **Dependencies**: DSA domain validation path after ASN.1 decode; consumed by the same invalid test recipe set.
- **Integration role**: Verifies semantic validation of subgroup order `q`, not only syntactic parsing of PEM/DER integers.
- **Risks covered**: Rejecting bad `q` is critical to avoid weak/invalid groups that can break security assumptions or interoperability.
- **Study notes**: Good candidate to trace where OpenSSL distinguishes parse success from domain-check failure in test assertions.

### `sources/security/openssl/test/recipes/15-test_dsaparam_data/invalid/p768_q160_too_small.pem`
- **Purpose**: Negative test vector for undersized DSA modulus (`p768`), explicitly below modern security minimums.
- **Important symbols/config**: DSA PARAMETERS PEM; filename encodes `(L=768, N=160)` with `too_small` as expected-fail condition.
- **Dependencies**: Size-policy checks in DSA parameter validation path, reached through recipe `15-test_dsaparam`.
- **Integration role**: Ensures lower-bound enforcement stays active and regressions do not re-allow legacy-weak parameter sizes.
- **Risks covered**: Prevents weak-parameter acceptance that would reduce discrete-log security margin.
- **Study notes**: Useful for mapping historical vs current acceptance policy in OpenSSL tests; pair with valid minimum-size vectors to confirm exact boundary behavior.

