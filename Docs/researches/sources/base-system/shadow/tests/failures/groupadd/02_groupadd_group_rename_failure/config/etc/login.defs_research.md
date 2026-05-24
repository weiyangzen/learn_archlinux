# Research: sources/base-system/shadow/tests/failures/groupadd/02_groupadd_group_rename_failure/config/etc/login.defs

Source group: `group-005261-dfd9817f1079`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `config/etc/group`
**Purpose**
Baseline `/etc/group` fixture for the `groupadd` failure test case (`02_groupadd_group_rename_failure`), defining existing group namespace and GID occupancy before the test action runs.

**Important symbols/configuration**
- Standard system groups (`root`, `daemon`, `bin`, ...), plus distro-style service groups (`www-data`, `Debian-exim`).
- Key GIDs already occupied: `100` (`users`), `101` (`crontab`), `102` (`Debian-exim`), and `65534` (`nogroup`).
- Group password field is uniformly `x` (shadowed group passwords via `/etc/gshadow`).

**Dependencies**
- Must stay aligned with `/etc/gshadow` group names.
- Interacts with `/etc/passwd` primary GID references.
- Used by `groupadd`/`groupmod` logic and GID allocation rules from `login.defs`.

**Integration role**
Provides the precondition map for collision/rename behavior: existing names and IDs constrain what rename/new-group operations should fail on.

**Risks**
- Any drift from `gshadow` or `passwd` can change failure mode from “rename failure” to generic database inconsistency.
- Small fixture edits (e.g., removing `users` or `Debian-exim`) can silently change next auto-assignable GID and invalidate expected outcomes.

**Study notes**
Focus on name/GID conflicts and whether the tested rename target already exists in this file.

---

## `config/etc/gshadow`
**Purpose**
Secure group metadata companion to `/etc/group`; fixture ensures shadow-group database exists during failure-path testing.

**Important symbols/configuration**
- Entries mirror `/etc/group` names one-for-one.
- Most groups use `*` in password field (effectively locked/no group password use).
- `crontab` and `Debian-exim` use `x` instead of `*`, making those entries intentionally distinct.

**Dependencies**
- Name parity with `/etc/group` is critical.
- Consulted by shadow utilities when mutating groups; rename flows may need atomic updates in both files.

**Integration role**
Ensures the test exercises multi-file update semantics (group + gshadow), not only `/etc/group`.

**Risks**
- If a rename updates `/etc/group` but not `/etc/gshadow`, test should catch partial-write behavior.
- Non-uniform password markers (`*` vs `x`) may affect code paths if parser/validation is strict.

**Study notes**
Verify whether expected failure asserts rollback consistency across both group databases.

---

## `config/etc/login.defs`
**Purpose**
Global policy fixture for shadow tools; supplies UID/GID allocation and behavior toggles used by `groupadd` family utilities.

**Important symbols/configuration**
- `GID_MIN 100`, `GID_MAX 60000` define automatic group ID allocation range.
- `SYSLOG_*`, `FAILLOG_ENAB`, and other login policies are present but mostly orthogonal to this specific test.
- `USERGROUPS_ENAB yes` may affect user-group cleanup semantics (not primary for group rename).

**Dependencies**
- Parsed by shadow binaries (`groupadd`, `useradd`, etc.).
- Effective allocation logic combines these bounds with occupied GIDs in `/etc/group`.

**Integration role**
Defines policy context so test behavior is deterministic across environments, especially auto-GID selection and validation.

**Risks**
- Changing `GID_MIN/MAX` can alter generated IDs and break expected failure triggers.
- Large file with legacy/obsolete keys; parser differences across versions may produce subtle behavior drift.

**Study notes**
For this test, prioritize `GID_MIN/GID_MAX` and any options directly consumed by `groupadd/groupmod`.

---

## `config/etc/passwd`
**Purpose**
User account fixture providing UID/GID ownership context that references groups in `/etc/group`.

**Important symbols/configuration**
- System/service accounts mapped to matching primary groups (`daemon:1`, `www-data:33`, etc.).
- `nobody` uses GID `65534`, tying to `nogroup`.
- `Debian-exim` account tied to group `102`.

**Dependencies**
- Primary GID values must correspond to valid groups in `/etc/group`.
- Password state for these users is in `/etc/shadow`.

**Integration role**
Ensures group operations are tested in a realistic account graph where groups are actively referenced by users.

**Risks**
- If a rename touches a group used as primary GID, tools may need careful consistency handling.
- Broken GID references can cause ancillary failures unrelated to the intended rename-failure assertion.

**Study notes**
Check whether the failing rename target/source is referenced as a primary group by any user (can affect allowed operations or rollback requirements).

---

## `config/etc/shadow`
**Purpose**
Secure password-aging fixture paired with `/etc/passwd`; keeps account database structurally complete for shadow tool execution in tests.

**Important symbols/configuration**
- `root` has a hashed password; most system accounts use `*` (locked).
- `Debian-exim` uses `!` (explicitly disabled login).
- Aging fields (`lastchg`, `max`, `warn`) are populated consistently.

**Dependencies**
- Username parity with `/etc/passwd` is required.
- Usually not directly involved in group rename logic, but required for coherent NSS/shadow environment in integration tests.

**Integration role**
Stabilizes test environment so groupadd/groupmod failure behavior is isolated from missing-account metadata issues.

**Risks**
- Username mismatch with `/etc/passwd` can create unrelated account-db errors.
- Historical hash formats (e.g., `$1$` MD5) may trigger warnings in stricter environments, though typically non-blocking for group tests.

**Study notes**
Treat as support fixture; only investigate deeply if test output indicates account/shadow validation errors rather than group rename errors.

