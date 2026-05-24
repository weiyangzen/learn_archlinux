# Research: sources/base-system/shadow/tests/cktools/pwck/10_pwck_missing_field_passwd_local/data/shadow

Source group: `group-004966-2de93477eff7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/10_pwck_missing_field_passwd_local/data/passwd`

**Purpose**
- Fixture `passwd` input for a `pwck` test case named `10_pwck_missing_field_passwd_local`.
- Provides local account records in classic 7-field `/etc/passwd` format for parser/consistency checks.

**Important symbols/configuration**
- Colon-separated schema appears as: `name:passwd_placeholder:uid:gid:gecos:home:shell`.
- Uses `x` in field 2, indicating password data is expected in `shadow`.
- Includes 10 system-style accounts (`root`, `daemon`, `bin`, …, `backup`) with low UIDs and service shells (`/bin/sh` mostly, `/bin/bash` for `root`).

**Dependencies**
- Coupled to companion `data/shadow` fixture for password-aging/auth fields.
- Consumed by shadow test tooling (`cktools/pwck`) and `pwck` logic that validates passwd field structure and passwd↔shadow consistency.

**Integration role**
- Acts as one half of an account-database pair under this test directory.
- Enables deterministic validation of local passwd parsing and cross-file account matching.

**Risks**
- Test name implies “missing field,” but this snippet itself shows well-formed 7-field lines; the actual missing-field trigger may be elsewhere in harness setup.
- Hard-coded legacy/system account assumptions can become brittle if test expectations depend on exact account set/order.

**Study notes**
- Verify how this case introduces the “missing field” condition (possibly via runner options, alternate fixture variant, or expected diagnostics).
- Check whether assertions are about syntax only, or also passwd/shadow membership parity.

---

### FILE: `sources/base-system/shadow/tests/cktools/pwck/10_pwck_missing_field_passwd_local/data/shadow`

**Purpose**
- Companion `shadow` fixture for the same `pwck` test case.
- Supplies secure password/aging fields corresponding to accounts in the `passwd` fixture.

**Important symbols/configuration**
- Standard 9-field `/etc/shadow` schema: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `root` has an MD5-style hash (`$1$...`); other service accounts use `*` (locked/non-login).
- Aging values are populated (`min=0`, `max=99999`, `warn=7`) and trailing optional fields are empty.

**Dependencies**
- Must stay aligned with `data/passwd` usernames for `pwck` cross-check behavior.
- Parsed by shadow utilities/test harness expecting strict colon-field counts and valid account keys.

**Integration role**
- Provides the authentication/aging side of local account DB validation in this test.
- Lets `pwck` exercise both per-line shadow parsing and passwd-shadow coherence checks.

**Risks**
- Legacy hash algorithm example (`$1$` MD5) may be interpreted differently across hardened builds/policies.
- Empty optional fields are valid but can expose parser edge-case differences if field-count handling changes.

**Study notes**
- Confirm whether this test expects errors from `passwd` formatting only, with `shadow` used as a control.
- Compare with adjacent `pwck` test cases to identify exact expected diagnostic string and failure mode.

