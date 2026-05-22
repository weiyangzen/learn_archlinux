# Research: sources/base-system/bluez/unit/test-ecc.c

## Purpose
ECDH/ECC validation for BlueZ shared ECC implementation: randomized key-pair consistency, known sample vectors, self-key sample, and invalid public-key behavior.

## Important Symbols / Config
- `PAIR_COUNT` = 200 random pair checks in `test_multi`.
- `test_sample(...)` computes both sides of shared secret and compares to expected `dhkey`.
- Fixed-vector tests: `test_sample_1`, `test_sample_2`, `test_sample_3`.
- Negative test: `test_invalid_pub` mutates half of public key and expects mismatch/failure count.
- Debug helpers: `print_buf`, `print_dump` for verbose hexdumps.

## Dependencies
- `src/shared/ecc.h` (`ecc_make_key`, `ecdh_shared_secret`).
- BlueZ tester + util hexdump + GLib.

## Integration Role
- Guards correctness of LE Secure Connections key agreement math.
- Ensures deterministic agreement with known vectors and robustness against malformed public data.

## Risks / Observations
- Randomized loop (`test_multi`) is good smoke coverage but not exhaustive and may hide rare edge cases.
- Negative-path validation checks mismatch rather than explicit error signaling from API.

## Study Notes
- Use `test_sample` as central logic reference; all fixed tests funnel through it.
- If ECC backend changes, re-run vector conformity first before touching randomized thresholds.
