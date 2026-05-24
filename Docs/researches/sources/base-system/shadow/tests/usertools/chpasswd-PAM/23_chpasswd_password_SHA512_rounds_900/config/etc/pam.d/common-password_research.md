# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/23_chpasswd_password_SHA512_rounds_900/config/etc/pam.d/common-password

Source group: `group-007636-af15672c88e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/23_chpasswd_password_SHA512_rounds_900/config/etc/pam.d/chpasswd`

**Purpose**
- Service-specific PAM entrypoint for `chpasswd` in this test fixture.
- Delegates all password-changing policy to shared config via `@include common-password`.

**Important symbols/config**
- `@include common-password`: pulls in the common password stack instead of defining modules locally.

**Dependencies**
- PAM include processing.
- The sibling file `.../pam.d/common-password` for actual module behavior.

**Integration role**
- Acts as the `chpasswd` service hook that binds `chpasswd` execution to the shared password module chain used in this test environment.

**Risks**
- Very thin config: behavior is fully indirect, so test intent is only as clear as `common-password`.
- If include resolution changes or file is missing, `chpasswd` behavior breaks immediately.

**Study notes**
- For debugging test outcomes, start here only to confirm include wiring, then inspect `common-password` for real control flow.


### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/23_chpasswd_password_SHA512_rounds_900/config/etc/pam.d/common-password`

**Purpose**
- Defines the password-change PAM stack shared by services (including `chpasswd` in this fixture).
- Mirrors a Debian/Ubuntu-style `pam-auth-update` managed layout.

**Important symbols/config**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module is `pam_unix`.
  - Control flag skips next rule on success (`success=1`), otherwise ignore and continue.
  - `obscure` enables additional password quality checks in `pam_unix`.
- `password requisite pam_deny.so`
  - Hard fail fallback when prior module did not succeed.
- `password required pam_permit.so`
  - Ensures a positive stack return path when needed (as noted in comments).

**Dependencies**
- PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- PAM control-flag semantics for jump/stack evaluation.
- External policy/defaults affecting `pam_unix` hashing behavior (not explicitly set in this file).

**Integration role**
- Central policy file consumed by service-specific PAM configs.
- In this test directory, it is the effective logic path for `chpasswd` password updates.

**Risks**
- No explicit hash algorithm or rounds options on `pam_unix.so`; for a scenario named `...SHA512_rounds_900`, this file alone does not enforce those values, so the test may rely on external defaults/config.
- `pam_permit.so` can mask “no-success-set” stack conditions by design; misreading this can confuse failure analysis.

**Study notes**
- Trace control flow in order with PAM jump semantics; do not read lines as simple allow/deny sequence.
- If validating SHA512/round count behavior, inspect adjacent fixture files (e.g., `login.defs` or module args) because this file does not encode them directly.

