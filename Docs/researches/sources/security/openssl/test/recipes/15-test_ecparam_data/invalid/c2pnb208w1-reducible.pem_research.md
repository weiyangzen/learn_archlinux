# Research: sources/security/openssl/test/recipes/15-test_ecparam_data/invalid/c2pnb208w1-reducible.pem

Source group: `group-027135-88ac906c549d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `c2pnb208w1-reducible.pem`
- **Purpose**: Negative EC-parameter fixture for binary-field curves (`characteristic-two-field`), intended to fail validation.
- **Important symbols/config**:
  - ASN.1 `SpecifiedECDomain` (`version=1`).
  - Field type: `characteristic-two-field`, `m=0xD0` (208), basis `ppBasis` with `(k1,k2,k3)=(1,2,61)`.
  - Includes explicit `a`, `b`, base point, order, cofactor.
  - Filename indicates the reduction polynomial is intentionally **reducible** (invalid for GF(2^m) domain parameters).
- **Dependencies**: OpenSSL EC/EC2M support and the `ecparam`/`pkeyparam` app parsers/checkers.
- **Integration role**: Picked up by `test/recipes/15-test_ecparam.t` via `@invalid = glob(data_file("invalid","*.pem"))`; expected failure for `ecparam -check`, `ecparam -check_named`, and `pkeyparam -check`.
- **Risks**:
  - Binary-field (`ec2m`) code paths are less commonly exercised than prime-field paths; regressions can hide here.
  - Failure surfacing may vary by provider/build (often rejected at load/convert stage rather than later semantic check).
- **Study notes**: Useful sample for understanding how OpenSSL encodes explicit GF(2^m) domains and where invalid polynomial structure gets rejected.

### `nistp256-nonprime.pem`
- **Purpose**: Negative prime-field fixture derived from P-256 explicit params, with a deliberately invalid field modulus.
- **Important symbols/config**:
  - Field type: `prime-field`.
  - `p` changed from valid P-256 prime (`...FFFFFFFF`) to `...FFFFFFFE` (non-prime).
  - Other parameters (`a`, `b`, generator, order, cofactor) match normal P-256-style explicit encoding.
- **Dependencies**: Same EC parameter parser/validator stack in OpenSSL.
- **Integration role**: Same `@invalid` failure expectations in `15-test_ecparam.t`.
- **Risks**:
  - Some versions/builds may report generic load failure rather than explicit “non-prime” diagnostics.
  - If validation is weakened, malformed domains like this could pass and undermine EC security assumptions.
- **Study notes**: Good for checking that field primality validation is enforced, not just structural ASN.1 parsing.

### `nistp256-offcurve.pem`
- **Purpose**: Negative fixture where domain coefficients are altered so the supplied base point is not on the curve.
- **Important symbols/config**:
  - `p` remains valid P-256 prime.
  - Coefficient `a` changed from valid `...FFFFFFFC` to `...FFFFFFF8`.
  - `G` remains the standard P-256 generator bytes, making it off-curve under modified equation.
- **Dependencies**: EC group consistency checks (`G` on-curve check) in validation path.
- **Integration role**: Included in invalid corpus for the same `ecparam`/`pkeyparam` checks.
- **Risks**:
  - If only syntactic checks run, off-curve parameter sets could be accepted.
  - Error reporting may be indirect (load failure) depending on app/provider path.
- **Study notes**: Minimal mutation case that isolates “generator-on-curve” validation behavior.

### `nistp256-wrongorder.pem`
- **Purpose**: Negative fixture with incorrect subgroup order for otherwise P-256-like parameters.
- **Important symbols/config**:
  - `p`, `a`, `b`, `G` align with valid P-256 explicit form.
  - Group order `n` mutated (`...FC632551` -> `...FD232551`), causing order check failure.
- **Dependencies**: EC group order verification (`EC_GROUP_check` path).
- **Integration role**: Invalid fixture in `15-test_ecparam.t`; expected to fail app-level checks.
- **Risks**:
  - Accepting wrong `n` can break subgroup assumptions and enable invalid-curve/small-subgroup style issues in downstream protocols.
  - This is one of the few fixtures that may emit a specific semantic error (`invalid group order`) rather than generic load rejection.
- **Study notes**: High-signal test for semantic group validation beyond ASN.1/shape correctness.

