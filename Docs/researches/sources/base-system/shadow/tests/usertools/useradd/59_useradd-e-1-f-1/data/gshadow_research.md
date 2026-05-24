# Research: sources/base-system/shadow/tests/usertools/useradd/59_useradd-e-1-f-1/data/gshadow

Source group: `group-007932-59f048f211ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/useradd/59_useradd-e-1-f-1/data/group`
- **Purpose:** Fixture `/etc/group` snapshot for this `useradd` test case.
- **Important symbols/config:** Standard system groups plus `foo:x:1000:`; `foo` group GID matches `foo` user’s primary GID in `passwd`.
- **Dependencies:** Parsed together with `gshadow`; relies on `useradd`/libshadow group-resolution logic.
- **Integration role:** Establishes baseline group state before running the `59_useradd-e-1-f-1` scenario, so post-run assertions can isolate effects of `-e -1 -f -1`.
- **Risks:** If group ordering, IDs, or `foo` entry drift, expected UID/GID linkage checks may fail for reasons unrelated to expiry/inactivity options.
- **Study notes:** This file is mostly control data; the key test-relevant entry is the preexisting `foo` group.

## `sources/base-system/shadow/tests/usertools/useradd/59_useradd-e-1-f-1/data/gshadow`
- **Purpose:** Fixture `/etc/gshadow` companion to `group`.
- **Important symbols/config:** Most groups use `*` (no usable group password); `foo:!::` indicates locked group password; `crontab`/`Debian-exim` use `x`.
- **Dependencies:** Consumed with `group`; consistency between group names across both files is required by shadow tools.
- **Integration role:** Prevents failures caused by missing/invalid gshadow state while testing `useradd` aging flags.
- **Risks:** Any name mismatch with `group` can cause parser/update errors that mask the target behavior under test.
- **Study notes:** Security state (`*`/`!`/`x`) is varied but appears secondary; primary role is structural consistency.

## `sources/base-system/shadow/tests/usertools/useradd/59_useradd-e-1-f-1/data/passwd`
- **Purpose:** Fixture `/etc/passwd` baseline including a non-system user `foo`.
- **Important symbols/config:** `foo:x:1000:1000::/tmp/foo:/bin/foobar`; UID/GID 1000 alignment with `group`; atypical shell `/bin/foobar` likely intentional fixture data.
- **Dependencies:** Must align with `shadow` entry for `foo`; interpreted by `useradd` account existence/default logic.
- **Integration role:** Defines account metadata so the test can focus on password-aging fields rather than account creation basics.
- **Risks:** Nonexistent shell/path assumptions can break in stricter environments; UID/GID collisions would invalidate test intent.
- **Study notes:** Presence of preexisting `foo` suggests this test may validate modification/edge behavior, not just first-time creation.

## `sources/base-system/shadow/tests/usertools/useradd/59_useradd-e-1-f-1/data/shadow`
- **Purpose:** Fixture `/etc/shadow` carrying password and aging state, including dynamic date tokening.
- **Important symbols/config:** `foo:!:@TODAY@:0:99999:7:::` is key; `!` means locked password; `@TODAY@` is a placeholder expected to be substituted by test harness.
- **Dependencies:** Requires harness preprocessing for `@TODAY@`; parsed with `passwd` and updated by shadow utilities.
- **Integration role:** Central file for validating `-e -1 -f -1` effects, since expiration/inactivity semantics are stored in shadow aging fields.
- **Risks:** Token substitution failures or timezone/date-handling issues can create flaky assertions; field-position misunderstandings can misinterpret expected outcomes.
- **Study notes:** This is the most behavior-critical fixture in the group; verify how harness maps `-e/-f` to shadow columns and sentinel `-1` behavior.

