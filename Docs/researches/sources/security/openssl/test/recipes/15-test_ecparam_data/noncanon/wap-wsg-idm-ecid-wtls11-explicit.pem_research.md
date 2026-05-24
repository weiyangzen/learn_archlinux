# Research: sources/security/openssl/test/recipes/15-test_ecparam_data/noncanon/wap-wsg-idm-ecid-wtls11-explicit.pem

Source group: `group-027136-98dc69458b83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `c2pnb163v1-explicit.pem`
- **Purpose:** Non-canonical explicit ECParameters fixture for parser acceptance tests.
- **Important symbols/config:** Binary field (`characteristic-two-field`), `ppBasis` with trinomial tuple `(1,2,8)`, explicit `a/b/G/n`, cofactor `h=2`.
- **Dependencies/integration:** Loaded by `15-test_ecparam.t` (`@noncanon`) via `openssl ecparam -check/-check_named` and `openssl pkeyparam -check`; requires EC + EC2M support.
- **Risks/study notes:** Legacy binary curve; hardening changes in ASN.1/EC decoding can break this fixture. Byte-identical to `wap-wsg-idm-ecid-wtls5-explicit.pem`.

### `c2pnb208w1-explicit.pem`
- **Purpose:** Non-canonical explicit fixture for X9.62 binary curve handling.
- **Important symbols/config:** Binary field, `ppBasis` tuple `(1,2,83)`, explicit domain parameters, unusually large cofactor `h=0xFE48`.
- **Dependencies/integration:** Same `@noncanon` load path in `15-test_ecparam.t`.
- **Risks/study notes:** Large cofactor and binary-field path make this a good regression trigger for parameter validation edge cases.

### `secp160k1-explicit.pem`
- **Purpose:** Non-canonical explicit prime-field Koblitz curve fixture.
- **Important symbols/config:** Prime field, `a=0`, `b=7`, explicit generator/order, `h=1`.
- **Dependencies/integration:** Exercised by `ecparam`/`pkeyparam` non-canonical acceptance tests.
- **Risks/study notes:** Old 160-bit curve; useful for legacy compatibility, not modern strength guidance.

### `secp192k1-explicit.pem`
- **Purpose:** Non-canonical explicit prime-field fixture.
- **Important symbols/config:** Prime field, `a=0`, `b=3`, explicit base point/order, `h=1`.
- **Dependencies/integration:** Same non-canonical acceptance path.
- **Risks/study notes:** Good coverage for 192-bit explicit prime parsing; legacy security level.

### `secp224k1-explicit.pem`
- **Purpose:** Non-canonical explicit prime-field fixture.
- **Important symbols/config:** Prime field, `a=0`, `b=5`, explicit `G/n`, `h=1`.
- **Dependencies/integration:** Same `@noncanon` parser/validator checks.
- **Risks/study notes:** Ensures explicit encoding acceptance for a less common secp*k1 size.

### `secp256k1-explicit.pem`
- **Purpose:** Non-canonical explicit fixture for widely recognized Koblitz prime curve.
- **Important symbols/config:** Prime field (`p` ending `...FC2F`), `a=0`, `b=7`, standard uncompressed `G`, `h=1`.
- **Dependencies/integration:** Non-canonical explicit decode/validate path.
- **Risks/study notes:** High-visibility curve; regressions here are impactful for interoperability.

### `secp521r1-explicit.pem`
- **Purpose:** Non-canonical explicit high-bit prime curve fixture.
- **Important symbols/config:** 521-bit prime field, long explicit `a/b/G/n`, `h=1`, includes seed BIT STRING.
- **Dependencies/integration:** Stresses large-integer explicit parameter decoding in `@noncanon`.
- **Risks/study notes:** Large ASN.1 object; good for length/overflow/normalization regressions.

### `sect113r1-explicit.pem`
- **Purpose:** Non-canonical explicit binary curve fixture.
- **Important symbols/config:** Binary field `m=113`, `tpBasis` with `k=9`, explicit `a/b/G/n`, `h=2`.
- **Dependencies/integration:** Same parser acceptance tests.
- **Risks/study notes:** Byte-identical to `wap-wsg-idm-ecid-wtls4-explicit.pem`; tests alias/equivalence scenarios.

### `sect113r2-explicit.pem`
- **Purpose:** Non-canonical explicit binary curve fixture (r2 variant).
- **Important symbols/config:** `characteristic-two-field`, `tpBasis(k=9)`, explicit parameters, `h=2`.
- **Dependencies/integration:** Included in `@noncanon` load checks.
- **Risks/study notes:** Similar structure to `sect113r1`; useful for curve-constant discrimination.

### `sect163k1-explicit.pem`
- **Purpose:** Non-canonical explicit binary Koblitz fixture.
- **Important symbols/config:** `m=163`, `ppBasis(3,6,7)`, `a=1`, `b=1`, `h=2`.
- **Dependencies/integration:** Tested by `ecparam`/`pkeyparam` non-canonical checks.
- **Risks/study notes:** Byte-identical to `wap-wsg-idm-ecid-wtls3-explicit.pem`.

### `sect163r2-explicit.pem`
- **Purpose:** Non-canonical explicit binary curve fixture.
- **Important symbols/config:** `m=163`, `ppBasis(3,6,7)`, `a=1`, nontrivial `b`, `h=2`.
- **Dependencies/integration:** Same `@noncanon` path.
- **Risks/study notes:** Covers explicit binary curve where `a/b` pattern differs from Koblitz forms.

### `sect193r1-explicit.pem`
- **Purpose:** Non-canonical explicit binary fixture.
- **Important symbols/config:** `m=193`, `tpBasis(k=15)`, explicit `a/b/G/n`, `h=2`.
- **Dependencies/integration:** Parsed/validated in non-canonical test subtests.
- **Risks/study notes:** Exercises mid-size binary-field decoding and basis handling.

### `sect193r2-explicit.pem`
- **Purpose:** Non-canonical explicit binary fixture (r2).
- **Important symbols/config:** `m=193`, `tpBasis(k=15)`, explicit domain constants, `h=2`.
- **Dependencies/integration:** Same non-canonical acceptance path.
- **Risks/study notes:** Companion to `sect193r1`; catches mix-ups between close curve families.

### `sect233k1-explicit.pem`
- **Purpose:** Non-canonical explicit binary Koblitz fixture.
- **Important symbols/config:** `m=233`, `tpBasis(k=74)`, `a=0`, `b=1`, `h=4`.
- **Dependencies/integration:** Loaded in all non-canonical checks.
- **Risks/study notes:** Byte-identical to `wap-wsg-idm-ecid-wtls10-explicit.pem`.

### `sect233r1-explicit.pem`
- **Purpose:** Non-canonical explicit binary fixture.
- **Important symbols/config:** `m=233`, `tpBasis(k=74)`, `a=1`, explicit `b/G/n`, `h=2`.
- **Dependencies/integration:** Same parser/validator role.
- **Risks/study notes:** Byte-identical to `wap-wsg-idm-ecid-wtls11-explicit.pem`.

### `sect239k1-explicit.pem`
- **Purpose:** Non-canonical explicit binary Koblitz fixture.
- **Important symbols/config:** `m=239`, `tpBasis(k=158)`, `a=0`, `b=1`, `h=4`.
- **Dependencies/integration:** Included in `@noncanon` acceptance tests.
- **Risks/study notes:** Useful for uncommon `tpBasis` exponent width handling.

### `sect283k1-explicit.pem`
- **Purpose:** Non-canonical explicit binary Koblitz fixture.
- **Important symbols/config:** `m=283`, `ppBasis(5,7,12)`, `a=0`, `b=1`, `h=4`.
- **Dependencies/integration:** Same non-canonical parser coverage.
- **Risks/study notes:** Covers pentanomial basis decoding, not just trinomial basis.

### `sect283r1-explicit.pem`
- **Purpose:** Non-canonical explicit binary fixture.
- **Important symbols/config:** `m=283`, `ppBasis(5,7,12)`, `a=1`, explicit `b/G/n`, `h=2`.
- **Dependencies/integration:** Parsed by `ecparam` and `pkeyparam` checks.
- **Risks/study notes:** Pairs with `sect283k1` to ensure Koblitz vs random curves are both accepted.

### `sect409k1-explicit.pem`
- **Purpose:** Non-canonical explicit large binary Koblitz fixture.
- **Important symbols/config:** `m=409`, `tpBasis(k=87)`, `a=0`, `b=1`, `h=4`.
- **Dependencies/integration:** Same non-canonical load/validate route.
- **Risks/study notes:** Large binary curve; useful for big-field parser robustness.

### `sect409r1-explicit.pem`
- **Purpose:** Non-canonical explicit large binary fixture.
- **Important symbols/config:** `m=409`, `tpBasis(k=87)`, `a=1`, explicit long parameters, `h=2`.
- **Dependencies/integration:** Included in non-canonical fixture set.
- **Risks/study notes:** Long INTEGER/OCTET values raise normalization/size regression sensitivity.

### `sect571k1-explicit.pem`
- **Purpose:** Non-canonical explicit very-large binary Koblitz fixture.
- **Important symbols/config:** `m=571`, `ppBasis(2,5,10)`, `a=0`, `b=1`, `h=4`.
- **Dependencies/integration:** Same `@noncanon` checks.
- **Risks/study notes:** Very large explicit params are strong stress tests for ASN.1 and BN paths.

### `sect571r1-explicit.pem`
- **Purpose:** Non-canonical explicit very-large binary fixture.
- **Important symbols/config:** `m=571`, `ppBasis(2,5,10)`, `a=1`, long explicit constants, `h=2`.
- **Dependencies/integration:** Loaded in all non-canonical acceptance subtests.
- **Risks/study notes:** High-complexity fixture; good canary for parser hardening side effects.

### `wap-wsg-idm-ecid-wtls1-explicit.pem`
- **Purpose:** Non-canonical explicit WTLS-named fixture.
- **Important symbols/config:** Binary field `m=113`, `tpBasis(k=9)`, `a=1`, `b=1`, `h=2`.
- **Dependencies/integration:** Ensures WTLS-labeled explicit params are accepted.
- **Risks/study notes:** Legacy/mobile-era curve namespace; tests alias support in curve resolution flow.

### `wap-wsg-idm-ecid-wtls10-explicit.pem`
- **Purpose:** Non-canonical explicit WTLS fixture.
- **Important symbols/config:** Binary `m=233`, `tpBasis(k=74)`, `a=0`, `b=1`, `h=4`.
- **Dependencies/integration:** Same non-canonical load checks.
- **Risks/study notes:** Byte-identical to `sect233k1-explicit.pem`; explicit alias duplication is intentional coverage.

### `wap-wsg-idm-ecid-wtls11-explicit.pem`
- **Purpose:** Non-canonical explicit WTLS fixture.
- **Important symbols/config:** Binary `m=233`, `tpBasis(k=74)`, `a=1`, `h=2`.
- **Dependencies/integration:** Included in `@noncanon`.
- **Risks/study notes:** Byte-identical to `sect233r1-explicit.pem`.

### `wap-wsg-idm-ecid-wtls3-explicit.pem`
- **Purpose:** Non-canonical explicit WTLS fixture.
- **Important symbols/config:** Binary `m=163`, `ppBasis(3,6,7)`, `a=1`, `b=1`, `h=2`.
- **Dependencies/integration:** Same parser acceptance path.
- **Risks/study notes:** Byte-identical to `sect163k1-explicit.pem`.

### `wap-wsg-idm-ecid-wtls4-explicit.pem`
- **Purpose:** Non-canonical explicit WTLS fixture.
- **Important symbols/config:** Binary `m=113`, `tpBasis(k=9)`, explicit `a/b`, `h=2`.
- **Dependencies/integration:** Non-canonical test coverage for WTLS identifiers.
- **Risks/study notes:** Byte-identical to `sect113r1-explicit.pem`.

### `wap-wsg-idm-ecid-wtls5-explicit.pem`
- **Purpose:** Non-canonical explicit WTLS fixture.
- **Important symbols/config:** Binary `m=163`, `ppBasis(1,2,8)`, explicit `a/b/G/n`, `h=2`.
- **Dependencies/integration:** Same acceptance checks.
- **Risks/study notes:** Byte-identical to `c2pnb163v1-explicit.pem`.

### `wap-wsg-idm-ecid-wtls8-explicit.pem`
- **Purpose:** Non-canonical explicit WTLS prime-field fixture.
- **Important symbols/config:** Prime field (short prime), `a=0`, `b=3`, explicit small-size `G/n`, `h=1`.
- **Dependencies/integration:** Adds prime-field WTLS coverage in non-canonical set.
- **Risks/study notes:** Small/legacy curve parameters; useful for decoder compatibility, not modern crypto profile.

### `wap-wsg-idm-ecid-wtls9-explicit.pem`
- **Purpose:** Non-canonical explicit WTLS prime-field fixture.
- **Important symbols/config:** Prime field (`...FC808F`), `a=0`, `b=3`, explicit `G/n`, `h=1`.
- **Dependencies/integration:** Same non-canonical parser/validator path.
- **Risks/study notes:** Similar shape to WTLS8 but larger field; helps catch size-threshold bugs in prime-field explicit parsing.



