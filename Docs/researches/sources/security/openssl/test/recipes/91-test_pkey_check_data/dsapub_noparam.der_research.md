# Research: sources/security/openssl/test/recipes/91-test_pkey_check_data/dsapub_noparam.der

Source group: `group-027207-d3c3516c68a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `dhpkey.pem`
- **Purpose:** Positive fixture for `openssl pkey -check` in `91-test_pkey_check.t`; expected to validate successfully.
- **Important symbols/config:** PEM `PRIVATE KEY` blob; treated as a DH key by test grouping (`@positive_tests` when `dh` is enabled).
- **Dependencies:** OpenSSL `pkey` command path; DH support not disabled (`unless disabled("dh")`).
- **Integration role:** Baseline “known-good private key” to prove validation path is functioning.
- **Risks:** If encoding/parameters drift, it could produce false failures and mask regressions in negative cases.
- **Study notes:** This file is not individually asserted for key fields in the recipe; behavior is entirely pass/fail under `-check`.

### `dsapub.pem`
- **Purpose:** Positive fixture for public-key validation (`-pubcheck -pubin`); expected to pass.
- **Important symbols/config:** PEM `PUBLIC KEY`; included in `@positive_pubtests` when DSA is enabled.
- **Dependencies:** DSA support must be enabled (`unless disabled("dsa")`).
- **Integration role:** Confirms a valid DSA public key with parameters is accepted.
- **Risks:** If test accidentally runs without DSA or with altered parser behavior, coverage drops.
- **Study notes:** Counterpart to `dsapub_noparam.der` negative case.

### `dsapub_noparam.der`
- **Purpose:** Negative public-key fixture; expected to fail public key checking.
- **Important symbols/config:** DER-encoded DSA public key (from filename/test intent) lacking required domain parameters (`noparam`).
- **Dependencies:** Checked with `-pubcheck -pubin`; DSA support required for this test case to run.
- **Integration role:** Ensures missing DSA parameter sets are rejected, not silently accepted.
- **Risks:** Binary fixture readability is low; accidental regeneration could change failure mode unnoticed.
- **Study notes:** Filename and recipe classification are the key semantics here; raw bytes are not self-describing in review.

### `ec_p256_bad_0.pem`
- **Purpose:** Negative EC private-key fixture for scalar-range validation.
- **Important symbols/config:** P-256 private key where scalar `k` is set to `n` (per recipe comment), equivalent to `0 mod n`, invalid.
- **Dependencies:** EC support must be enabled (`unless disabled("ec")`); checked with `openssl pkey -check`.
- **Integration role:** Verifies OpenSSL rejects boundary-invalid scalar at curve order.
- **Risks:** Off-by-one/range bugs in validators are security-relevant; this case guards one boundary.
- **Study notes:** Important distinction: mathematically reduced scalar may look valid mod `n`, but encoding-level key validity rejects it.

### `ec_p256_bad_1.pem`
- **Purpose:** Negative EC private-key fixture for second boundary condition.
- **Important symbols/config:** P-256 private key where scalar `k = n+1` (recipe comment), equivalent to `1 mod n`, still invalid as encoded value.
- **Dependencies:** EC enabled; validated via `-check`.
- **Integration role:** Complements `ec_p256_bad_0.pem` to cover adjacent invalid range behavior.
- **Risks:** If implementation incorrectly normalizes instead of rejecting, invalid keys could pass.
- **Study notes:** Together with `_bad_0`, this documents strict scalar-range enforcement beyond modular equivalence.

### `rsapub_17k.pem`
- **Purpose:** Negative public-key fixture for oversized RSA key handling.
- **Important symbols/config:** PEM `PUBLIC KEY`; listed as “Too big RSA public key” in `@negative_pubtests`.
- **Dependencies:** Public-key check path (`-pubcheck -pubin`) and RSA parser limits.
- **Integration role:** Exercises upper-bound/key-size sanity checks and resource-limit behavior.
- **Risks:** Large-key parsing can stress memory/CPU; limits must fail safely and predictably.
- **Study notes:** Name suggests ~17k-bit RSA modulus; exact threshold logic lives in OpenSSL internals, not this fixture.

### `sm2_bad_0.pem`
- **Purpose:** Negative SM2 private-key fixture for scalar-range validation.
- **Important symbols/config:** SM2 key with scalar `k = n` (recipe comment), equivalent to `0 mod n`, invalid.
- **Dependencies:** SM2 enabled (`unless disabled("sm2")`); checked with `-check`.
- **Integration role:** Confirms SM2-specific private scalar constraints are enforced.
- **Risks:** Accepting out-of-range SM2 private scalars can undermine key correctness/security assumptions.
- **Study notes:** Recipe explicitly documents SM2 range rule as `1 <= k < n-1`.

### `sm2_bad_1.pem`
- **Purpose:** Negative SM2 private-key fixture for upper-range overflow case.
- **Important symbols/config:** SM2 key with `k = n+1` (recipe comment), invalid despite modular reduction equivalence.
- **Dependencies:** SM2 enabled; private-key validation via `openssl pkey -check`.
- **Integration role:** Boundary-adjacent rejection test paired with `sm2_bad_0.pem`.
- **Risks:** Normalization-vs-rejection bugs could incorrectly accept malformed keys.
- **Study notes:** Mirrors EC bad-case strategy but against SM2’s distinct allowed interval.

### `sm2_bad_neg1.pem`
- **Purpose:** Negative SM2 private-key fixture for disallowed `n-1` value.
- **Important symbols/config:** SM2 key with scalar `k = n-1` (recipe comment), invalid specifically for SM2 range policy.
- **Dependencies:** SM2 enabled; tested under `-check`.
- **Integration role:** Captures SM2 rule difference from common EC expectation (`n-1` is rejected here per recipe comments).
- **Risks:** Algorithm-specific boundary handling is easy to regress when sharing EC code paths.
- **Study notes:** This is the most semantically distinctive SM2 fixture in the set because it targets policy difference, not just overflow.

