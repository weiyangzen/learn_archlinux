# Research: sources/base-system/shadow/tests/usertools/usermod/26_usermod-e-1/data/shadow

Source group: `group-008117-319ad35b02a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/26_usermod-e-1/data/shadow`

### Purpose
Static test fixture for `/etc/shadow` used by the `usermod` test case `26_usermod-e-1` (likely validating behavior of `usermod -e -1`, i.e., clearing account expiration).

### Important symbols / configuration
- Shadow record format per line:  
  `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`
- `root` has a hashed password (`$1$...`), normal aging fields.
- Most system accounts use `*` in password field (login-disabled).
- `Debian-exim` uses `!` (also locked/disabled semantics).
- `foo` uses `blahblah` as password field content (fixture data, not a standard hash string).
- Aging defaults are mostly:
  - `lastchg=12977`
  - `min=0`
  - `max=99999`
  - `warn=7`
  - `inactive/expire/reserved` empty

### Dependencies
- Consumed by Shadow suite test harness for `usermod` tooling.
- Interpreted by code paths that parse and rewrite shadow entries (field-preserving behavior matters).

### Integration role
- Provides baseline account state before running the test action.
- Ensures test can detect whether `usermod` updates only intended fields (especially expiration) without corrupting unrelated users/fields.

### Risks
- Fixture includes password-like material (`root` hash and `foo:blahblah`), so accidental reuse outside tests would be unsafe.
- Parser/rewriter bugs could be masked if test only checks target user but not full-file stability.
- Mixed lock markers (`*`, `!`) and non-hash token (`blahblah`) may expose edge-case handling differences.

### Study notes
- Focus review on how `usermod -e -1` maps to shadow field 8 (`expire`) and whether blanking is represented correctly.
- Verify test assertions include:
  - target user field change,
  - no unintended mutation of non-target entries,
  - delimiter/field-count preservation.

