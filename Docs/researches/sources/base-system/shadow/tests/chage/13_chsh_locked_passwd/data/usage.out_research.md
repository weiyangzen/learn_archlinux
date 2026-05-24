# Research: sources/base-system/shadow/tests/chage/13_chsh_locked_passwd/data/usage.out

Source group: `group-004586-4d7bac1a7553`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/13_chsh_locked_passwd/data/usage.out`

**Purpose**
- Captures expected `chage` error output when `/etc/passwd.lock` already exists but has no PID, and `chage` cannot acquire the passwd lock.

**Important symbols / configuration**
- Lock path: `/etc/passwd.lock`
- Target file mentioned by lock failure: `/etc/passwd`
- Error strings under test:
  - `existing lock file /etc/passwd.lock without a PID`
  - `cannot lock /etc/passwd; try again later.`

**Dependencies**
- Depends on `chage` lock-handling behavior and exact emitted text.
- Test harness likely performs literal or near-literal output comparison against this fixture.

**Integration role**
- Serves as a golden-output fixture in the `shadow` test suite for lock-contention/lock-corruption behavior.
- Helps verify defensive handling of stale or malformed lock files.

**Risks**
- Brittle to wording/punctuation changes in `chage` diagnostics.
- Path assumptions (`/etc/passwd*`) may reduce portability if test environment remaps passwd databases.
- Locale differences could break matching if output is localized.

**Study notes**
- This fixture indicates the scenario is specifically “lock file exists but lacks PID,” not generic contention.
- Useful anchor for reviewing related tests around `lckpwdf`/passwd file locking and stale lock recovery semantics.

