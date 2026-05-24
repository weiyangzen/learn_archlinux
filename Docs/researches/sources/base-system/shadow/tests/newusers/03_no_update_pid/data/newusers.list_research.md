# Research: sources/base-system/shadow/tests/newusers/03_no_update_pid/data/newusers.list

Source group: `group-006609-25889015b7d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/03_no_update_pid/data/newusers.list`

**Purpose**
- Test fixture input for `newusers` in scenario `03_no_update_pid`.
- Defines one account (`foo`) to be created/updated during the test.

**Important symbols / configuration**
- Entry format: `login:password:uid:gid:gecos:home:shell` (with empty fields allowed).
- Line content:
  - `login`: `foo`
  - `password`: `fooPass2` (cleartext in fixture; test likely checks hashing/update behavior)
  - `uid`: `4242`
  - `gid`: empty (tool/default policy decides group handling)
  - `gecos`: `User Foo - Gecos Field`
  - `home`: empty
  - `shell`: `/bin/sh`

**Dependencies**
- Consumed by `newusers` test harness and parser logic.
- Behavior depends on system/test defaults for omitted GID and home directory.

**Integration role**
- Acts as the authoritative input record that should drive `foo` account state in passwd/shadow outputs for this case.
- Pairs with the fixture `shadow` file to validate password and aging fields after processing.

**Risks / edge cases**
- Empty GID/home can produce environment-dependent outcomes if defaults differ.
- Cleartext password in fixture is intentional for deterministic test setup but sensitive if reused outside test context.

**Study notes**
- Compare with expected post-run passwd/group/shadow artifacts to confirm exactly which fields `newusers` mutates in this scenario.
- Focus on whether update semantics occur without PID-file side effects (per test name).

---

## FILE: `sources/base-system/shadow/tests/newusers/03_no_update_pid/data/shadow`

**Purpose**
- Baseline `/etc/shadow` fixture for the same test case.
- Provides pre-existing accounts plus a `foo` entry that should be updated/validated by test execution.

**Important symbols / configuration**
- Standard shadow fields: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- Most system accounts use locked password marker `*`; `Debian-exim` uses `!`.
- `foo` entry:
  - `passwd`: `@PASS_DES fooPass2@` (template token for expected hash from `fooPass2`, likely algorithm-tagged by harness preprocessing)
  - `lastchg`: `@TODAY@` (token for dynamic current-day substitution)
  - Aging policy: `min=0`, `max=99999`, `warn=7`.

**Dependencies**
- Token expansion mechanism in the shadow test framework (`@...@` placeholders).
- Coupled to `newusers.list` password input and to date-sensitive test execution.

**Integration role**
- Serves as expected/seeded credential state to assert `newusers` behavior in `03_no_update_pid`.
- Ensures password hashing and date fields can be checked deterministically despite runtime variability.

**Risks / edge cases**
- Date token (`@TODAY@`) can cause flakiness if timezone/day-boundary handling is inconsistent in CI.
- Hash token expansion must match crypt backend/config; algorithm mismatch can fail tests.
- Fixture portability depends on parser tolerating distro-specific account set ordering/content.

**Study notes**
- Verify where token substitution occurs (preprocessor vs assertion layer) to understand failure modes.
- Check whether the test asserts unchanged non-target accounts to detect unintended global shadow rewrites.

