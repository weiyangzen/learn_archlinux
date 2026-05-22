# Research: sources/base-system/bluez/unit/test-crypto.c

## Purpose
Cryptographic test suite for BlueZ shared crypto primitives: key derivation (`h6`), ATT signing/verification, GATT DB hash, and SI-related helpers (`sef`, `sih`).

## Important Symbols / Config
- Global crypto handle: `static struct bt_crypto *crypto`.
- `test_h6`: known-vector validation for `bt_crypto_h6`.
- ATT signing fixtures via `struct test_data`:
  - `test_sign` exercises `bt_crypto_sign_att` with varying message lengths and counters.
- `test_gatt_hash`: validates `bt_crypto_gatt_hash` over 7 structured chunks (M0..M6).
- `test_verify_sign`: checks pass, bad-signature, and too-short-message paths with `bt_crypto_verify_att_sign`.
- `test_sef`, `test_sih`: known vectors for set identity related helpers.
- `main`: registers `/crypto/*` tests and manages crypto object lifecycle.

## Dependencies
- `src/shared/crypto.h`, `util.h`, `tester.h`.
- GLib + libc string helpers.

## Integration Role
- Core regression safety net for security-critical primitives used by ATT/GATT and LE audio/security procedures.
- Ensures interoperability by locking behavior to published/expected vectors.

## Risks / Observations
- One assertion pattern in `test_sign` appears odd: if signing fails, it does `g_assert(true)` (no failure), which may mask operational errors.
- Pure vector testing gives strong determinism but limited stochastic edge coverage.

## Study Notes
- Start with `test_data_1..5` and verify counter/endian assumptions in ATT signature layout.
- `test_gatt_hash` demonstrates canonical attribute serialization expectations.
