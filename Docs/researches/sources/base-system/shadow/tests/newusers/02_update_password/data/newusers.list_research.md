# Research: sources/base-system/shadow/tests/newusers/02_update_password/data/newusers.list

Source group: `group-006605-ebb8499d939a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/02_update_password/data/newusers.list`

**Purpose**
- Test input for `newusers` in the `02_update_password` scenario.
- Defines one account record intended to set/update user `foo` with password `fooPass2`.

**Important symbols / configuration**
- Line format follows `newusers` colon fields: `login:passwd:uid:gid:gecos:home:shell`.
- Record:
  - `login`: `foo`
  - `passwd`: `fooPass2` (plaintext test fixture input)
  - `uid/gid`: empty (`::`) so defaults/allocation logic is exercised
  - `gecos`: `User Foo - Gecos Field`
  - `home`: empty (default behavior expected)
  - `shell`: `/bin/sh`

**Dependencies**
- Consumed by shadow test harness invoking `newusers`.
- Behavior depends on system/login defaults (UID/GID/home policy) and password hashing configuration in test environment.

**Integration role**
- Serves as the “requested state” input; paired with expected post-run `shadow` data to validate password update semantics.

**Risks**
- Plaintext password in fixture is intentional for tests but must stay in test-only scope.
- Empty UID/GID/home fields make assertions sensitive to environment defaults if harness isolation is weak.

**Study notes**
- Compare this requested password (`fooPass2`) against expected hashed output in companion `shadow` fixture.
- Confirm parser handling of empty intermediate fields and explicit shell assignment.


### FILE: `sources/base-system/shadow/tests/newusers/02_update_password/data/shadow`

**Purpose**
- Expected `/etc/shadow`-style state after running the password-update test.
- Verifies that `foo`’s password entry is updated correctly while baseline system accounts remain unchanged.

**Important symbols / configuration**
- Standard shadow fields: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
- Most system accounts use locked markers (`*` or `!`) in password field.
- Key assertion entry:
  - `foo:@PASS_DES fooPass2@:@TODAY@:0:99999:7:::`
  - `@PASS_DES fooPass2@` indicates harness-expanded expected hash (DES scheme tokenized by test macros).
  - `@TODAY@` indicates dynamic substitution for current day count in `lastchg`.

**Dependencies**
- Requires macro/token substitution by test framework (`@PASS_DES ...@`, `@TODAY@`).
- Coupled to hashing backend support and deterministic expectation logic in shadow’s test utilities.

**Integration role**
- Acts as golden output for result comparison after `newusers` execution in `02_update_password`.
- Ensures both password transformation and timestamp update behavior are validated.

**Risks**
- Hash algorithm/token assumptions can fail on builds without matching crypt support.
- Date token handling may cause flaky tests if `@TODAY@` expansion or timezone/day-boundary handling is inconsistent.

**Study notes**
- Focus validation on `foo` line rather than static daemon entries.
- Confirm test intent: update existing user password, not user creation, by checking unchanged surrounding account lines.

