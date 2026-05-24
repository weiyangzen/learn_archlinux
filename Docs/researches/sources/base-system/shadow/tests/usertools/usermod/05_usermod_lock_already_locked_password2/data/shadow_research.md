# Research: sources/base-system/shadow/tests/usertools/usermod/05_usermod_lock_already_locked_password2/data/shadow

Source group: `group-008035-8e658ccfbdab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/05_usermod_lock_already_locked_password2/data/shadow`

### Purpose
Fixture `/etc/shadow` content for a `usermod` test case about locking an account whose password is already locked (`foo` has a leading `!`).

### Important symbols / configuration
- Shadow entry format used: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- `foo:!blahblahblah:...`
  - Key test input: password field already starts with `!` (locked marker).
- `root:$1$...`
  - Real hash present for root (MD5-crypt style).
- Many system users use `*` in password field (non-login/disabled auth).
- `Debian-exim:!` shows another locked-style entry with only `!`.

### Dependencies
- Consumed by shadow suite test harness for `usermod` behavior.
- Depends on parser/semantics of shadow password markers:
  - `!<hash>` = locked password
  - `*` = no valid password auth entry

### Integration role
- Provides deterministic pre-state for test `05_usermod_lock_already_locked_password2`.
- Validates lock operation handling when account is already locked (idempotency / no corruption of password field).

### Risks
- Marker semantics (`!` vs `*`) are implementation-sensitive; incorrect assumptions can break expected test outcomes.
- Legacy hash format (`$1$`) is weak cryptographically, but acceptable in test fixtures.

### Study notes
- Compare before/after fixture in this test to confirm exact expected transformation of `foo`’s password field.
- In this case, `foo` is the only normal user with an already-locked non-empty password token, making it the primary assertion target.

