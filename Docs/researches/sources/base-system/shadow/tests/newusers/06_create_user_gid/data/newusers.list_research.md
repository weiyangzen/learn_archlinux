# Research: sources/base-system/shadow/tests/newusers/06_create_user_gid/data/newusers.list

Source group: `group-006621-0273bf23047f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/06_create_user_gid/data/group`
- **Purpose:** Group database fixture for `newusers` test `06_create_user_gid`; defines existing groups, including `foo:x:4242:`.
- **Important symbols/config:** Standard `/etc/group` format `name:passwd:GID:members`. Key test value is `foo` with **GID 4242**.
- **Dependencies:** Must stay consistent with `gshadow` group names and with `passwd` primary GIDs.
- **Integration role:** Provides the group namespace that `newusers` should reuse when creating user `foo` with explicit GID 4242.
- **Risks:** If `foo` group entry is missing or GID mismatched, test intent changes (may trigger group creation or failure path instead of reuse path).
- **Study notes:** Track whether this file is pre-state or expected-state in harness logic; presence of `foo` suggests validation of “bind user to existing GID”.

### `sources/base-system/shadow/tests/newusers/06_create_user_gid/data/gshadow`
- **Purpose:** Shadow-group companion fixture to `group`.
- **Important symbols/config:** `/etc/gshadow` format `name:passwd:admins:members`; mostly `*`, with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** Group name set should mirror `group` (including `foo`), even when member/admin lists are empty.
- **Integration role:** Ensures group-security metadata remains structurally valid after `newusers` operations.
- **Risks:** Name drift vs `group` can cause account tool inconsistencies or test false negatives unrelated to target behavior.
- **Study notes:** This file carries no direct password hash checks for `foo`; focus is presence/consistency.

### `sources/base-system/shadow/tests/newusers/06_create_user_gid/data/newusers.list`
- **Purpose:** Input line consumed by `newusers`.
- **Important symbols/config:** `foo:fooPass::4242:User Foo - Gecos Field::/bin/sh`
  - Username `foo`
  - Plaintext password token `fooPass` (to be hashed by tool/test harness)
  - Empty UID field (`::`) => auto UID allocation
  - Explicit primary GID `4242`
  - GECOS set
  - Empty home field, shell `/bin/sh`
- **Dependencies:** Drives resulting entries in `passwd` and `shadow`; relies on `group` containing GID 4242.
- **Integration role:** Core test stimulus for “create user with explicit existing GID”.
- **Risks:** Field-position mistakes silently test different behavior; empty home handling may vary by defaults.
- **Study notes:** This is the strongest indicator of test objective; parse against canonical `newusers` field order.

### `sources/base-system/shadow/tests/newusers/06_create_user_gid/data/passwd`
- **Purpose:** Account database fixture containing expected/validated user records including `foo`.
- **Important symbols/config:** `foo:x:1000:4242:User Foo - Gecos Field::/bin/sh`
  - Auto-assigned UID shown as `1000`
  - Primary GID is `4242` (test-critical)
  - Empty home directory field preserved
- **Dependencies:** Must align with `group`/`gshadow` for GID and with `shadow` for password aging/auth fields.
- **Integration role:** Verifies `newusers` account creation output, especially UID allocation + explicit GID application.
- **Risks:** UID assumptions can be brittle if fixture generation depends on local policy; empty home may be distro-policy sensitive.
- **Study notes:** Compare only semantics needed by this case (user created, gid used), not unrelated system account lines.

### `sources/base-system/shadow/tests/newusers/06_create_user_gid/data/shadow`
- **Purpose:** Password-aging/auth fixture corresponding to `passwd`.
- **Important symbols/config:** `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::`
  - `@PASS_DES ...@` placeholder indicates harness-substituted hash expectation
  - `@TODAY@` placeholder indicates run-date substitution
  - Aging defaults `0:99999:7`
- **Dependencies:** Must include same usernames as `passwd`; hash/date placeholders depend on test framework preprocessing.
- **Integration role:** Confirms `newusers` produced a valid shadow entry for `foo` with expected hashing/date semantics.
- **Risks:** Hash algorithm or placeholder-expansion mismatches can fail test independently of GID behavior.
- **Study notes:** Treat placeholder macros as framework contracts; check where they are expanded to understand determinism.

