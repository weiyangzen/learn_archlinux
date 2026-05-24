# Research: sources/security/gnutls/tests/cert-tests/email-certs/chain.exclude.test.example.com

Source group: `group-026716-ad3a93fc0a0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/security/gnutls/tests/cert-tests/email-certs/chain.exclude.test.example.com](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/cert-tests/email-certs/chain.exclude.test.example.com)
- Purpose: Negative fixture for email verification with a chain-level exclusion rule.
- Important symbols/configuration: 2-cert PEM chain. Leaf is `CN=invalid@example.com` with SAN `email:test@example.com`. Issuer/root `CN=CA-0` is self-signed, `CA:TRUE`, with critical Name Constraints `Excluded: email:example.com`; root KU is cert/crl sign, EKU is OCSP signing.
- Dependencies: X.509 Name Constraints enforcement, SAN email matching logic, chain validation in `certtool`.
- Integration role: Used by `email.sh` tests 1 and 2 (`--verify-email test@example.com` and `invalid@example.com`), both expected `rc=1` (failure). Included in `cert-tests/Makefile.am` `EXTRA_DIST`.
- Risks: Regressions in excluded-subtree handling (domain-level email constraints) can cause false accepts.
- Study notes: Useful to isolate “SAN matches but excluded by issuer constraints” behavior.

## [sources/security/gnutls/tests/cert-tests/email-certs/chain.invalid.example.com](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/cert-tests/email-certs/chain.invalid.example.com)
- Purpose: Negative fixture for mismatched email identities under a permitted constraint policy.
- Important symbols/configuration: 2-cert chain. Leaf SAN is `email:test@cola.com`; leaf CN is `invalid@example.com`. Root has critical Name Constraints `Permitted: email:example.com`.
- Dependencies: Name Constraints permitted-subtree checks plus SAN email identity matching.
- Integration role: `email.sh` tests 5 and 6, both expected failure (`rc=1`) for `invalid@example.com` and `test@cola.com`.
- Risks: Ambiguity around SAN-vs-subject fallback can hide constraint bugs if matcher logic changes.
- Study notes: Contrasts with `chain.test.example.com-2` (same style CA constraint, different leaf SAN).

## [sources/security/gnutls/tests/cert-tests/email-certs/chain.test.example.com](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/cert-tests/email-certs/chain.test.example.com)
- Purpose: Baseline positive/negative email match fixture without Name Constraints.
- Important symbols/configuration: 2-cert chain. Leaf SAN `email:test@example.com`; root is self-signed `CA:TRUE` with no Name Constraints extension.
- Dependencies: Basic SAN email verification path in `certtool`.
- Integration role: `email.sh` test 3 expects success (`rc=0`) for `test@example.com`; test 4 expects failure (`rc=1`) for `invalid@example.com`.
- Risks: If test semantics drift, this baseline can mask whether failures are from constraints vs simple identity mismatch.
- Study notes: Treat as control case for the other constrained-chain fixtures.

## [sources/security/gnutls/tests/cert-tests/email-certs/chain.test.example.com-2](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/cert-tests/email-certs/chain.test.example.com-2)
- Purpose: Positive constrained-chain fixture (permitted email subtree with matching leaf SAN).
- Important symbols/configuration: 2-cert chain. Leaf SAN `email:test@example.com`. Root has critical Name Constraints `Permitted: email:example.com`.
- Dependencies: Combined behavior of SAN matching and permitted Name Constraints.
- Integration role: `email.sh` test 7 expects success (`rc=0`) for `test@example.com`; test 8 expects failure (`rc=1`) for `invalid@example.com`.
- Risks: Off-by-one or domain-scope bugs in permitted subtree checks could wrongly reject valid mailbox names.
- Study notes: Complements `chain.invalid.example.com` to bracket allowed vs disallowed SAN values under the same constraint style.

## [sources/security/gnutls/tests/cert-tests/email-certs/oversized-san.pem](/home/sansha/Github/learn_archlinux/sources/security/gnutls/tests/cert-tests/email-certs/oversized-san.pem)
- Purpose: Regression fixture for oversized SAN handling in email verification (comment in `email.sh` references issue `#1825`).
- Important symbols/configuration: Single self-signed cert (`CA:TRUE`) with subject `emailAddress=test@example.com,CN=example.com`; SAN contains one very long email value (256 `a` characters).
- Dependencies: Robust SAN parsing/bounds handling, fallback behavior involving DN email attribute, and verification path using explicit trust load.
- Integration role: `email.sh` test 9 runs `certtool --verify --verify-email test@example.com` with `--load-ca-certificate` pointing to the same file; expected `rc=1`.
- Risks: Boundary-length SAN parsing bugs (memory safety or truncation) and inconsistent fallback semantics.
- Study notes: This fixture is primarily an edge-case parser/verification guard, not a normal identity-success case.

