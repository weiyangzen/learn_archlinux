# Research: sources/base-system/shadow/tests/subids/58_newusers_with_subids/data/newusers.list

Source group: `group-007209-a38d2e225a48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/58_newusers_with_subids/data/group`
- **Purpose:** Seed/expected `/etc/group` fixture for test `58_newusers_with_subids`; defines baseline system groups plus `foo:x:1000:`.
- **Important symbols/config:** Group format `name:passwd:GID:members`; `foo` group at GID `1000` aligns with user `foo`.
- **Dependencies:** Must stay consistent with `gshadow` (same group names/order expectations) and `passwd` (`foo` primary GID).
- **Integration role:** Input/output reference for `newusers` test verifying account+group state when subids are used.
- **Risks:** Any mismatch with `gshadow` or `passwd` can create false failures unrelated to subid logic.
- **Study notes:** Mostly Debian-like canonical group set; presence of `foo` indicates test expects user-private group creation/existence.

### `sources/base-system/shadow/tests/subids/58_newusers_with_subids/data/gshadow`
- **Purpose:** Companion secure group fixture mirroring `group`.
- **Important symbols/config:** `group:password:admins:members`; most entries locked with `*`; some use `x` (`crontab`, `Debian-exim`) to reference `group` password field behavior.
- **Dependencies:** Must map 1:1 with `group` entries, including `foo`.
- **Integration role:** Ensures group metadata consistency checks pass while testing `newusers` + subid flow.
- **Risks:** Divergence from `group` (missing/extra names) can fail parsing/consistency before subid assertions run.
- **Study notes:** `foo:*::` indicates no explicit group admin/member list for test user.

### `sources/base-system/shadow/tests/subids/58_newusers_with_subids/data/newusers.list`
- **Purpose:** Input record consumed by `newusers`.
- **Important symbols/config:** Single line `foo:fooPass:::User Foo - Gecos Field::/bin/sh`; key fields are login, plaintext password input, gecos, shell.
- **Dependencies:** Expected transformations appear in `passwd` and `shadow`.
- **Integration role:** Drives creation/update path for `foo` used to validate password handling and subid assignment.
- **Risks:** Field-position sensitivity; extra/missing colons would alter semantics.
- **Study notes:** Empty UID/GID/home fields imply defaults chosen by tool/policy during test harness execution.

### `sources/base-system/shadow/tests/subids/58_newusers_with_subids/data/passwd`
- **Purpose:** `/etc/passwd` fixture representing expected post-processing account database.
- **Important symbols/config:** `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh`; `x` means shadow password storage.
- **Dependencies:** `foo` must align with `group` (`GID 1000`) and `shadow` (password aging/hash entry).
- **Integration role:** Assertion target that `newusers` produced correct visible account fields.
- **Risks:** Inconsistency with `newusers.list` gecos/shell or with `shadow` username breaks test intent.
- **Study notes:** Home field for `foo` is empty (`::/bin/sh`), intentionally testing acceptance of blank home.

### `sources/base-system/shadow/tests/subids/58_newusers_with_subids/data/shadow`
- **Purpose:** `/etc/shadow` fixture for secure password and aging expectations.
- **Important symbols/config:** `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::` uses harness placeholders:
  - `@PASS_DES fooPass@` => expected DES-hash expansion for `fooPass`.
  - `@TODAY@` => substitution with current day count at test runtime.
- **Dependencies:** Username set must match `passwd`; aging policy values should match test defaults.
- **Integration role:** Verifies `newusers` wrote password hash/aging correctly rather than only creating passwd entry.
- **Risks:** Placeholder expansion policy changes (hash algorithm/day source) can break this fixture.
- **Study notes:** Mixed lock markers (`*`, `!`, empty root password) reflect legacy baseline and are likely inherited fixture state.

### `sources/base-system/shadow/tests/subids/58_newusers_with_subids/data/subgid`
- **Purpose:** Expected subordinate GID allocation file entry.
- **Important symbols/config:** `foo:100000:10000` => user `foo` owns subgid range start `100000`, count `10000`.
- **Dependencies:** Should pair with matching `subuid` entry for same user/range.
- **Integration role:** Core assertion for “with_subids” behavior: `newusers` should provision subordinate IDs.
- **Risks:** Range overlap or policy drift in allocator defaults would invalidate expected values.
- **Study notes:** Single-entry file isolates verification to newly managed user.

### `sources/base-system/shadow/tests/subids/58_newusers_with_subids/data/subuid`
- **Purpose:** Expected subordinate UID allocation file entry.
- **Important symbols/config:** `foo:100000:10000` mirrors `subgid`.
- **Dependencies:** Must remain synchronized with `subgid`; depends on subid feature being enabled in tested build/config.
- **Integration role:** Confirms user namespace-related subordinate UID assignment on user creation/update.
- **Risks:** If allocator baseline changes, hardcoded start/count become brittle.
- **Study notes:** Symmetric subuid/subgid ranges suggest test checks deterministic default allocation, not custom policy.

