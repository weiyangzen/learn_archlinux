# Research: sources/base-system/shadow/tests/newusers/30_create_user_different_groupname/data/newusers.list

Source group: `group-006710-4a3b4c95f915`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/30_create_user_different_groupname/data/group`
- **Purpose:** Baseline `/etc/group` fixture for a `newusers` test where the target user’s primary group name is different from the username.
- **Important symbols/config:**
  - `bar:x:1000:` predefines group `bar` with GID `1000`.
  - No `foo` group entry exists, which is central to the scenario.
- **Dependencies:** Must stay consistent with `gshadow` (`bar:*::`) and resulting `passwd` (`foo` uses GID `1000`).
- **Integration role:** Drives group-name-to-GID resolution during `newusers` processing of `newusers.list`.
- **Risks:** If `bar` is removed/renumbered, test semantics change (could become “auto-create group” or fail for unknown group).
- **Study notes:** Confirms the test intent is “user `foo` attached to existing group `bar`,” not “create matching private group.”

### `sources/base-system/shadow/tests/newusers/30_create_user_different_groupname/data/gshadow`
- **Purpose:** Secure group-shadow fixture paired with `group`.
- **Important symbols/config:**
  - `bar:*::` mirrors `group` entry for `bar`.
  - Mostly `*`/`x` password markers across system groups.
- **Dependencies:** Structural parity with `group` is required by shadow suite expectations.
- **Integration role:** Ensures group metadata layer is coherent when `newusers` mutates account DB fixtures.
- **Risks:** Drift from `group` can produce failures unrelated to the specific `newusers` behavior being tested.
- **Study notes:** This file is mostly support data; key check is that `bar` exists here too.

### `sources/base-system/shadow/tests/newusers/30_create_user_different_groupname/data/newusers.list`
- **Purpose:** Input to `newusers` for the case under test.
- **Important symbols/config:**
  - `foo:fooPass::bar:User Foo - Gecos Field::/bin/sh`
  - Empty UID field (`::`) implies auto-assigned UID.
  - GID/group field is **name** `bar` (not numeric), testing name lookup.
  - Empty home field before shell (`::/bin/sh`).
- **Dependencies:** Consumed against `group`/`gshadow` fixtures where `bar` must exist.
- **Integration role:** Primary stimulus for test `30_create_user_different_groupname`.
- **Risks:** Format sensitivity (colon positions) can silently alter semantics.
- **Study notes:** This single line encodes the whole behavior claim: create user `foo` with password `fooPass`, primary group `bar`.

### `sources/base-system/shadow/tests/newusers/30_create_user_different_groupname/data/passwd`
- **Purpose:** Expected `/etc/passwd` result fixture after applying `newusers.list`.
- **Important symbols/config:**
  - New account line: `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh`
  - Username `foo`, UID auto-assigned `1000`, primary GID `1000` (from group `bar`), shell `/bin/sh`.
  - No dedicated `foo` group is represented here; mapping is via numeric GID.
- **Dependencies:** Must align with `group` where `bar` has GID `1000`.
- **Integration role:** Verifies user record creation and correct GID resolution path.
- **Risks:** UID/GID expectations can be brittle if fixture baselines or allocation policy change.
- **Study notes:** Core assertion: `newusers` accepts group **name** different from login and binds correctly.

### `sources/base-system/shadow/tests/newusers/30_create_user_different_groupname/data/shadow`
- **Purpose:** Expected `/etc/shadow` result fixture including created user password entry.
- **Important symbols/config:**
  - `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::`
  - `@PASS_DES ...@` and `@TODAY@` are test-time placeholders/macros (hashing/date substitution).
  - Standard aging fields `0:99999:7`.
- **Dependencies:** Coupled to `newusers.list` plaintext password and harness macro expansion.
- **Integration role:** Validates password-setting side effects of account creation, not just passwd/group linkage.
- **Risks:** Hash algorithm policy or macro handling changes can break expected output matching.
- **Study notes:** This file confirms password provisioning happened for `foo` and is normalized through test macros, not hardcoded hash text.

