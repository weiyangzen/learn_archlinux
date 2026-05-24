# Research: sources/base-system/shadow/tests/usertools/01/04_useradd_add_user_with_existing_UID_fail/useradd.err

Source group: `group-007276-b03fee5aa4ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../04_useradd_add_user_with_existing_UID_fail/group`
- **Purpose:** `/etc/group` fixture for a negative `useradd` test; pre-seeds group namespace, including `test1:x:4242:`.
- **Important symbols/config:** Group format `name:passwd:gid:members`; critical datum is GID `4242` for `test1`.
- **Dependencies:** Parsed by `useradd`/NSS-shadow tooling during test execution; should align with `gshadow`.
- **Integration role:** Part of the synthetic account DB snapshot used before invoking `useradd` with an already-used UID.
- **Risks:** Fixture drift (missing system groups), mismatch with `gshadow`, or accidental edits to `test1` entry can invalidate expected behavior.
- **Study notes:** Verify test harness mounts/points `useradd` at this fixture (not host `/etc/group`).

### FILE: `.../04_useradd_add_user_with_existing_UID_fail/gshadow`
- **Purpose:** Secure-group companion fixture for `group`.
- **Important symbols/config:** `test1:!::` indicates locked/disabled group password; entries mirror `group` names.
- **Dependencies:** Must stay synchronized with `group`; read by shadow-aware group utilities.
- **Integration role:** Completes realistic group DB state so failure tested is specifically UID uniqueness, not DB inconsistency.
- **Risks:** Name/order mismatch with `group` can cause unrelated failures.
- **Study notes:** Check whether harness validates strict parity between `group` and `gshadow`.

### FILE: `.../04_useradd_add_user_with_existing_UID_fail/passwd`
- **Purpose:** `/etc/passwd` fixture establishing an existing user `test1` with UID `4242`.
- **Important symbols/config:** Critical record `test1:x:4242:4242::/home/test1:/bin/sh`; standard 7-field passwd format.
- **Dependencies:** Directly consumed by `useradd` uniqueness checks; should be coherent with `shadow` and group IDs.
- **Integration role:** Primary source that makes UID `4242` non-unique, triggering expected failure path.
- **Risks:** If `test1` UID changes or entry removed, test no longer exercises duplicate-UID logic.
- **Study notes:** Confirm whether test invokes `useradd -u 4242 ...` explicitly or via config defaults.

### FILE: `.../04_useradd_add_user_with_existing_UID_fail/shadow`
- **Purpose:** `/etc/shadow` fixture paired with `passwd`.
- **Important symbols/config:** `test1:!:@TODAY@:0:99999:7:::` uses `@TODAY@` token (likely harness-substituted) and locked password `!`.
- **Dependencies:** Requires token substitution mechanism in test runner; must contain same usernames as `passwd`.
- **Integration role:** Provides valid shadow state so UID-collision test runs in a realistic auth DB context.
- **Risks:** Unexpanded `@TODAY@` may break parsers; passwd/shadow user mismatch can mask intended assertion.
- **Study notes:** Locate token expansion step to ensure deterministic date handling across environments.

### FILE: `.../04_useradd_add_user_with_existing_UID_fail/useradd.err`
- **Purpose:** Golden stderr expectation for the failing command.
- **Important symbols/config:** Exact diagnostic text: `useradd: UID 4242 is not unique`.
- **Dependencies:** Tied to `useradd` message wording, locale, and version behavior.
- **Integration role:** Assertion artifact proving failure reason is duplicate UID (not generic command failure).
- **Risks:** Message-string brittleness across shadow versions/locales; tests may fail on harmless wording changes.
- **Study notes:** Prefer locale-fixed execution (`LC_ALL=C`) or pattern-based matching if suite portability is a concern.

