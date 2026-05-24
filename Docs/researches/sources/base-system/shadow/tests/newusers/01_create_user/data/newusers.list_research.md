# Research: sources/base-system/shadow/tests/newusers/01_create_user/data/newusers.list

Source group: `group-006601-1a07e73fddc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/01_create_user/data/group`

- **Purpose:** Static group database fixture for the `newusers` “create user” test case.
- **Important symbols/config:** Standard `/etc/group` format (`name:password:GID:members`); includes system groups plus `foo:x:1000:` to align with a primary group for user `foo`.
- **Dependencies:** Must stay consistent with matching entries in `passwd` (`foo` has GID `1000`) and `gshadow` (`foo:*::`).
- **Integration role:** Acts as expected/controlled group-state input for test execution around account creation.
- **Risks:** Any mismatch of group name/GID across files can cause false failures; editing system-group IDs can unintentionally change test assumptions.
- **Study notes:** `x` in field 2 indicates shadowed group passwords; mostly empty member lists imply primary-group mapping rather than supplemental membership testing.

## `sources/base-system/shadow/tests/newusers/01_create_user/data/gshadow`

- **Purpose:** Shadow group database fixture paired with `group`.
- **Important symbols/config:** `/etc/gshadow` format (`name:passwd:admins:members`); most entries use `*` (no group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Must mirror every group name present in `group`; especially includes `foo:*::`.
- **Integration role:** Validates that `newusers`-related flows preserve coherent group-shadow state.
- **Risks:** Divergence from `group` entries can trigger integrity-check failures; `x` vs `*` semantics may matter if parser behavior is under test.
- **Study notes:** Empty admin/member fields indicate this case is not exercising group administration/membership updates.

## `sources/base-system/shadow/tests/newusers/01_create_user/data/newusers.list`

- **Purpose:** Input line for `newusers` command to create/update user `foo`.
- **Important symbols/config:** Single record in `newusers` format: `login:passwd:uid:gid:gecos:home:shell`; here UID/GID/home omitted, gecos set, shell `/bin/sh`.
- **Dependencies:** Expected outcomes appear in `passwd` and `shadow` fixtures for `foo` (GECOS and password hash behavior).
- **Integration role:** Primary stimulus for this test scenario (“01_create_user”).
- **Risks:** Field-position mistakes silently change semantics (e.g., empty UID/GID vs explicit values); plaintext password in test data requires careful handling outside test context.
- **Study notes:** Omitted UID/GID implies allocator/default-group behavior is expected to be exercised by `newusers`.

## `sources/base-system/shadow/tests/newusers/01_create_user/data/passwd`

- **Purpose:** Account database fixture including expected `foo` passwd entry.
- **Important symbols/config:** `/etc/passwd` format (`name:passwd:uid:gid:gecos:home:shell`); `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh`.
- **Dependencies:** `foo` UID/GID mapping must align with `group` (`foo` group ID 1000); password placeholder `x` corresponds to actual hash in `shadow`.
- **Integration role:** Verifies user creation metadata (UID/GID assignment, gecos, shell, home field handling).
- **Risks:** Inconsistencies with `shadow` or `group` can hide whether failures are due to `newusers` logic or fixture drift.
- **Study notes:** Empty home directory field for `foo` reflects the omitted home field in `newusers.list`, useful for checking defaulting behavior.

## `sources/base-system/shadow/tests/newusers/01_create_user/data/shadow`

- **Purpose:** Secure password-aging fixture including expected `foo` shadow entry.
- **Important symbols/config:** `/etc/shadow` format; `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::` uses test placeholders for hash and current day.
- **Dependencies:** `foo` must also exist in `passwd`; placeholder tokens imply harness-side substitution/normalization before comparison.
- **Integration role:** Confirms password processing (hash generation algorithm token and date stamping) during `newusers` execution.
- **Risks:** Time-dependent (`@TODAY@`) and algorithm-dependent (`@PASS_DES ...@`) expectations can become brittle if hashing defaults/policies change.
- **Study notes:** Mixed lock markers (`*`, `!`, empty root password) indicate this fixture preserves diverse baseline account states while focusing assertions on `foo`.

