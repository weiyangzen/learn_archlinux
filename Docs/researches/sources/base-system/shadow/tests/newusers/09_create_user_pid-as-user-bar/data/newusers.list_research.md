# Research: sources/base-system/shadow/tests/newusers/09_create_user_pid-as-user-bar/data/newusers.list

Source group: `group-006633-c42cdb58ed85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/09_create_user_pid-as-user-bar/data/group`
- **Purpose:** Baseline/expected `/etc/group` state for this `newusers` test case, including preexisting system groups plus `bar` and resulting `foo`.
- **Important symbols/configuration:** `bar:x:1042:` and `foo:x:1043:` are the key records; `foo` group exists with its own GID (`1043`) after processing.
- **Dependencies:** Consumed with `passwd`, `shadow`, and `gshadow` fixtures by the shadow test harness; must stay numerically consistent with GIDs referenced in `passwd`.
- **Integration role:** Verifies group database outcome when creating user `foo` from `newusers.list`.
- **Risks:** Drift between this file and `passwd`/`gshadow` (especially GID mismatches) can create false failures or hide regressions.
- **Study notes:** No explicit members listed; behavior under test is identity/GID assignment, not supplementary membership.

### `sources/base-system/shadow/tests/newusers/09_create_user_pid-as-user-bar/data/gshadow`
- **Purpose:** Companion secure-group database fixture (`/etc/gshadow`) aligned to `group`.
- **Important symbols/configuration:** `bar:x::` and `foo:*::`/`foo:*::` style entries encode password/admin/member fields; most system groups are locked with `*`.
- **Dependencies:** Must mirror group names from `group`; parsed alongside `group` by account-management tools/tests.
- **Integration role:** Ensures `newusers` updates remain coherent across both group backends.
- **Risks:** Inconsistent lock markers (`*` vs `x`) are intentional in many fixtures, but accidental edits can change semantics and break expected auth/group behavior.
- **Study notes:** Presence of `foo` here confirms the test expects private-group creation metadata, not only `/etc/group` changes.

### `sources/base-system/shadow/tests/newusers/09_create_user_pid-as-user-bar/data/newusers.list`
- **Purpose:** Input record fed to `newusers` for this scenario.
- **Important symbols/configuration:** `foo:fooPass:bar::User Foo - Gecos Field::/bin/sh`
  - login=`foo`
  - cleartext password token=`fooPass` (hashed later into `shadow`)
  - third field is `bar` (non-numeric ID reference under test)
  - empty fields defer defaults for group/home handling
- **Dependencies:** Interpretation depends on `newusers` field parsing rules and existing `bar` identity in fixture databases.
- **Integration role:** Primary trigger for the case behavior; expected outputs in `passwd`/`shadow`/group files derive from this single line.
- **Risks:** Ambiguous semantics of non-numeric ID fields are exactly the regression surface; small parser changes can alter UID/GID resolution.
- **Study notes:** This case is centered on name-based ID resolution rather than purely numeric UID/GID input.

### `sources/base-system/shadow/tests/newusers/09_create_user_pid-as-user-bar/data/passwd`
- **Purpose:** Expected `/etc/passwd` result after applying `newusers.list`.
- **Important symbols/configuration:** `foo:x:1042:1043:User Foo - Gecos Field::/bin/sh` is the key assertion.
  - `foo` UID is `1042` (same numeric UID as existing `bar`)
  - `foo` primary GID is `1043` (new `foo` group)
- **Dependencies:** Must align with `group` (`foo` GID `1043`, `bar` GID `1042`) and `shadow` account presence.
- **Integration role:** Confirms account creation output and ID mapping behavior for this test variant.
- **Risks:** Shared UID (`bar` and `foo` both `1042`) is unusual; if policy defaults change to disallow/re-map duplicate UIDs, this fixture will fail.
- **Study notes:** This file captures the core expected behavior under test more explicitly than the input file.

### `sources/base-system/shadow/tests/newusers/09_create_user_pid-as-user-bar/data/shadow`
- **Purpose:** Expected `/etc/shadow` result, including password material and aging fields.
- **Important symbols/configuration:** `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::` uses test macros:
  - `@PASS_DES fooPass@` = expected hash expansion for `fooPass`
  - `@TODAY@` = dynamic day value at test runtime
- **Dependencies:** Requires harness support for macro substitution/normalization; must correspond to `passwd` user entries.
- **Integration role:** Verifies password hashing + account aging defaults for newly created `foo`.
- **Risks:** Hash algorithm policy or date-handling changes can break this expectation even if user creation succeeds.
- **Study notes:** `bar:!` remains locked, helping isolate that only `foo` is modified by this input.

