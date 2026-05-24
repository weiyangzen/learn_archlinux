# Research: sources/base-system/shadow/tests/usertools/usermod/08_usermod_unlock_already_unlocked_password2/data/shadow

Source group: `group-008045-45c99593c951`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/usermod/08_usermod_unlock_already_unlocked_password2/data/shadow`

### Purpose
Fixture `shadow` file used by a `usermod` test case (`unlock_already_unlocked_password2`) to model account password states before running the test.

### Important symbols / configuration
- Shadow format per line: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- `root` has a classic MD5-crypt hash (`$1$...`), i.e., a normal usable password entry.
- Most system users use `*` (non-login / no password auth).
- `Debian-exim` uses `!` (locked password marker).
- `foo` uses `unusedblahblahblah` with no lock prefix (`!`/`*`), indicating an *unlocked-form* password field (likely intentionally invalid as auth material, but not lock-marked).
- Aging fields (`12977`, `99999`, `7`) are consistent defaults for test stability.

### Dependencies
- Consumed by shadow test harness and `usermod` behavior under test.
- Relies on shadow-utils parsing rules for lock markers and password field semantics.

### Integration role
- Provides baseline account database state for validating how `usermod` handles unlocking when target user (`foo`) is already not lock-marked.
- Supports regression coverage around “no-op unlock” behavior and side effects on shadow entries.

### Risks / edge cases
- Test behavior is tightly coupled to exact shadow field semantics (`!` vs `*` vs other strings).
- Date/aging numbers are static and synthetic; if tooling starts validating them more strictly, fixture may become brittle.
- Presence of a real-looking root hash in fixtures can be confusing during audits, even if test-only.

### Study notes
- For shadow-utils tests, password-field prefix semantics are usually more important than cryptographic validity of the token.
- This fixture intentionally mixes lock states across accounts to ensure parser/command logic distinguishes target-user behavior from unrelated entries.

