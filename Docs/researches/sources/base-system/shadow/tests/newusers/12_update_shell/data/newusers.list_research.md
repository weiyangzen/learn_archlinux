# Research: sources/base-system/shadow/tests/newusers/12_update_shell/data/newusers.list

Source group: `group-006645-9123f1627527`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/12_update_shell/data/newusers.list`

**Purpose**
- Input fixture for `newusers` in test `12_update_shell`; defines the desired account state for user `foo`, especially login shell `/bin/bash`.

**Important symbols/configuration**
- Record format is `login:passwd:uid:gid:gecos:home:shell`.
- `foo:fooPass2:::User Foo - Gecos Field::/bin/bash` leaves UID/GID/home empty so defaults or existing values are used, while explicitly setting password source text and shell.
- Empty home field (`::/bin/bash` at end) is intentional test data to check update behavior without home override.

**Dependencies**
- Consumed by `newusers` test harness/parser in shadow test suite.
- Paired with baseline `passwd` and expected `shadow` fixtures in same directory.

**Integration role**
- Drives the operation under test: updating an existing user entry’s shell (and likely password hash refresh) rather than creating a full new account from scratch.

**Risks**
- Colon-delimited fields are brittle; one misplaced colon changes semantic meaning.
- Plaintext password in fixture is acceptable for tests but must never leak into production docs/scripts.

**Study notes**
- Compare this line directly against `passwd`/`shadow` `foo` entries to see which attributes are expected to change vs remain inherited.

---

## FILE: `sources/base-system/shadow/tests/newusers/12_update_shell/data/passwd`

**Purpose**
- `/etc/passwd`-style fixture representing account database state including system users plus target user `foo`.

**Important symbols/configuration**
- Standard 7-field passwd format: `name:passwd_placeholder:uid:gid:gecos:home:shell`.
- `foo` entry: `foo:x:65535:65535:User Foo - Gecos Field::/bin/bash`.
- `x` indicates password hash is stored in shadow file.
- `foo` has empty home field and shell `/bin/bash`, matching update-shell scenario expectations.

**Dependencies**
- Interpreted alongside shadow fixture to model complete account state.
- Used by shadow/newusers tests to validate resulting passwd metadata after processing `newusers.list`.

**Integration role**
- Serves as expected or staged account DB snapshot where shell update for `foo` is visible in passwd-level data.

**Risks**
- UID/GID `65535` is edge-case-ish and could expose assumptions in code paths that treat high IDs specially.
- Empty home directory for `foo` may trigger behavior differences if code assumes non-empty home.

**Study notes**
- In shell-focused tests, passwd is the authoritative location for shell field checks; password validation belongs to shadow fixture.

---

## FILE: `sources/base-system/shadow/tests/newusers/12_update_shell/data/shadow`

**Purpose**
- `/etc/shadow`-style fixture for password-aging and hash data, including expected transformed password entry for `foo`.

**Important symbols/configuration**
- Standard shadow fields: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `foo` line uses macros/placeholders: `@PASS_DES fooPass2@` and `@TODAY@`.
- Most system users use locked markers (`*` or `!`), while `foo` is expected to have a generated DES-style hash token from `fooPass2`.

**Dependencies**
- Depends on test harness macro expansion (`@PASS_DES ...@`, `@TODAY@`) before comparison.
- Coupled with passwd fixture and `newusers.list` input to verify end-to-end update behavior.

**Integration role**
- Verifies that running `newusers` updates password-related state and date fields correctly while preserving policy fields (`0:99999:7`).

**Risks**
- Hash algorithm token (`PASS_DES`) can become fragile if default hashing policies change.
- Date placeholder dependence means harness time-handling must be deterministic.

**Study notes**
- Focus on macro resolution pipeline: test likely asserts semantic correctness after expansion, not literal raw tokens.
- Distinguish shell update validation (passwd) from credential update validation (shadow) when tracing failures.

