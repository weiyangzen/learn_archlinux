# Research: sources/base-system/shadow/tests/newusers/08_create_user_pid_other-gid/data/newusers.list

Source group: `group-006629-55aacc684f97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/08_create_user_pid_other-gid/data/group`

- **Purpose:** Baseline `/etc/group` fixture plus expected `foo` group (`gid=4243`) for this `newusers` test case.
- **Important symbols/config:** `foo:x:4243:` is the key line; standard system groups provide realistic surrounding state.
- **Dependencies:** Must align with `gshadow` (`foo` entry present) and with `passwd`/`newusers.list` (`foo` user uses primary GID `4243`).
- **Integration role:** Validates that account creation/update uses an existing non-default primary group.
- **Risks:** If `foo` GID differs across files, test may fail for the wrong reason (fixture inconsistency vs tool behavior).
- **Study notes:** This fixture models Debian-like defaults, so behavior is tested in a near-real group namespace.

## `sources/base-system/shadow/tests/newusers/08_create_user_pid_other-gid/data/gshadow`

- **Purpose:** Companion secure group database fixture for `group`.
- **Important symbols/config:** `foo:*::` exists, matching `group` membership metadata without explicit admins/members.
- **Dependencies:** Must stay in lockstep with `group` names; especially `foo`.
- **Integration role:** Ensures `newusers` interactions with group metadata are exercised with both public and shadow group files present.
- **Risks:** Divergence from `group` can cause failures unrelated to the UID/GID scenario under test.
- **Study notes:** Most entries are locked (`*`), while some use `x`; this appears to mirror mixed real-world fixture states.

## `sources/base-system/shadow/tests/newusers/08_create_user_pid_other-gid/data/newusers.list`

- **Purpose:** Input command list for `newusers`.
- **Important symbols/config:** `foo:fooPass:4242:4243:User Foo - Gecos Field::/bin/sh` sets explicit UID `4242`, primary GID `4243`, gecos, empty home field, shell `/bin/sh`.
- **Dependencies:** Requires `group`/`gshadow` to already define GID `4243` (`foo` group).
- **Integration role:** Core stimulus for this test: create/update user with UID and primary GID that are different values.
- **Risks:** Empty home field behavior depends on `newusers` defaults; if defaults vary by build/config, expectations may shift.
- **Study notes:** This is the minimal single-user case, isolating UID/GID mapping behavior.

## `sources/base-system/shadow/tests/newusers/08_create_user_pid_other-gid/data/passwd`

- **Purpose:** Expected/fixture `/etc/passwd` state including resulting `foo` account.
- **Important symbols/config:** `foo:x:4242:4243:User Foo - Gecos Field::/bin/sh` confirms UID/GID and gecos from `newusers.list`.
- **Dependencies:** Must match `newusers.list` (identity fields) and `group` (GID existence).
- **Integration role:** Primary assertion surface for visible account metadata after `newusers` processing.
- **Risks:** If harness compares full file text, unrelated ordering/format differences can create brittle failures.
- **Study notes:** Inclusion of many system users suggests this fixture tests mutation in-place, not isolated single-line generation.

## `sources/base-system/shadow/tests/newusers/08_create_user_pid_other-gid/data/shadow`

- **Purpose:** Expected/fixture `/etc/shadow` state for password-aging and hashed password fields, including `foo`.
- **Important symbols/config:** `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::` uses harness placeholders for hash generation and current day.
- **Dependencies:** Tied to `newusers.list` plaintext password and test framework macro expansion (`@PASS_DES ...@`, `@TODAY@`).
- **Integration role:** Verifies password is stored hashed and aging fields are initialized correctly for the created user.
- **Risks:** Hash algorithm or date macro handling can vary by build/runtime; test is sensitive to harness substitution correctness.
- **Study notes:** Placeholder macros indicate deterministic templating is used instead of hardcoding host-specific hash/date outputs.

