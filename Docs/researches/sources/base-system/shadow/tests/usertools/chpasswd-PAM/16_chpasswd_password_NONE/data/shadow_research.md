# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/16_chpasswd_password_NONE/data/shadow

Source group: `group-007609-63b2bd784a0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/16_chpasswd_password_NONE/data/shadow`

### Purpose
Fixture input for a `chpasswd` + PAM test case (`16_chpasswd_password_NONE`). It provides a synthetic `/etc/shadow` state before the test action runs.

### Important symbols / configuration
- Standard shadow record format: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- Password field variants used intentionally:
  - `root:$1$...` (MD5-crypt style hash).
  - Many system accounts with `*` (non-login/locked style).
  - `Debian-exim:!` (explicitly locked style).
  - `lp:test2` and `nobody:test` (plain tokens, not hash-prefixed).
- `@TODAY@` placeholder appears in `lastchg` for `lp` and `nobody`; meant for runtime substitution by the test harness.
- Aging defaults repeated broadly: `min=0`, `max=99999`, `warn=7`.

### Dependencies
- Shadow-utils parsing/serialization behavior for `/etc/shadow`.
- Test harness templating that replaces `@TODAY@`.
- PAM behavior under the specific `PASSWORD_NONE` scenario configured elsewhere in this test directory.

### Integration role
Acts as deterministic seed data to verify how `chpasswd` behaves with mixed account states (hashed, locked, and plain-token entries) under PAM-driven password policy for this case.

### Risks
- If `@TODAY@` is not substituted, parsing/validation may fail or produce non-representative results.
- Presence of plain password tokens (`test`, `test2`) is insecure in real systems; safe only as isolated test data.
- Root hash algorithm (`$1$` MD5) is legacy; behavior can differ on systems/builds with stricter crypto policy defaults.

### Study notes
- Compare this input against the expected post-run shadow file in the same test case to isolate what `PASSWORD_NONE` changes.
- Track specifically whether `lp`/`nobody` password field transformations and `lastchg` updates are the assertion focus.
- Confirm in harness scripts where `@TODAY@` expansion occurs to avoid misreading failures as `chpasswd` regressions.

