# Research: sources/base-system/shadow/tests/failures/userdel/15_userdel_rename_subgid_failure/data/userdel.err

Source group: `group-005583-65e2f78a299b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/userdel/15_userdel_rename_subgid_failure/data/group`
- **Purpose**: Test fixture for `/etc/group` during a `userdel` failure scenario.
- **Important symbols/config**:
  - Standard system groups with fixed GIDs (`root:0`, `nogroup:65534`, etc.).
  - No obvious custom user-private groups that would complicate deletion logic.
- **Dependencies**:
  - Parsed alongside `gshadow` for group metadata consistency.
  - Indirectly related to account records in `passwd`/`shadow` by shared names and IDs.
- **Integration role**:
  - Provides baseline group database so the test isolates failure handling around `subgid` write/rename rather than malformed groups.
- **Risks**:
  - If fixture diverges from expected distro defaults, test behavior may differ across environments.
- **Study notes**:
  - Compare with `gshadow` entry-for-entry to confirm the failure is not caused by group DB mismatch.

### FILE: `sources/base-system/shadow/tests/failures/userdel/15_userdel_rename_subgid_failure/data/gshadow`
- **Purpose**: Companion fixture for `/etc/gshadow`.
- **Important symbols/config**:
  - Most groups use `*` in password field (locked/no password use).
  - `crontab` and `Debian-exim` use `x` in this fixture.
- **Dependencies**:
  - Must stay synchronized by group name with `group`.
- **Integration role**:
  - Ensures user/group deletion code paths see a valid shadow-group file while testing a separate `subgid` rename failure.
- **Risks**:
  - Any parser strictness around unusual password tokens (like `x`) could create side effects unrelated to `subgid`.
- **Study notes**:
  - Validate whether this fixture is reused in nearby failure tests; drift could mask root-cause attribution.

### FILE: `sources/base-system/shadow/tests/failures/userdel/15_userdel_rename_subgid_failure/data/passwd`
- **Purpose**: Fixture for `/etc/passwd` with standard system/service accounts.
- **Important symbols/config**:
  - No explicit target “normal” login user; mostly system users plus `nobody`.
  - UID/GID mappings are conventional Debian-style values.
- **Dependencies**:
  - Account names should align with `shadow` and related groups.
- **Integration role**:
  - Supplies valid account database so `userdel` reaches subordinate-ID update stage.
- **Risks**:
  - Absence of a clearly deletable user in this snippet means the test harness likely injects target user elsewhere; unclear coupling if viewed alone.
- **Study notes**:
  - Check surrounding test driver/script for which username is deleted and how fixture is staged into fake `/etc`.

### FILE: `sources/base-system/shadow/tests/failures/userdel/15_userdel_rename_subgid_failure/data/shadow`
- **Purpose**: Fixture for `/etc/shadow`.
- **Important symbols/config**:
  - Locked service accounts (`*`), disabled `Debian-exim` (`!`), hashed password for `root`.
  - Standard aging fields present.
- **Dependencies**:
  - Must match usernames in `passwd`.
- **Integration role**:
  - Keeps authentication DB valid so failure being asserted is specifically file-write handling for `subgid`.
- **Risks**:
  - If shadow/passwd mismatch occurs, `userdel` may fail earlier and bypass the intended rename-failure path.
- **Study notes**:
  - Confirm test asserts exact stderr and exit code for the `subgid` write failure, not generic account DB failure.

### FILE: `sources/base-system/shadow/tests/failures/userdel/15_userdel_rename_subgid_failure/data/subuid`
- **Purpose**: Fixture for `/etc/subuid`.
- **Important symbols/config**:
  - Single range: `root:200000:10000`.
- **Dependencies**:
  - Related subsystem: subordinate ID allocation (`subuid`/`subgid`) used by shadow tools.
- **Integration role**:
  - Demonstrates subordinate-ID files are part of account-management mutation path.
- **Risks**:
  - Only `subuid` is present in provided files; missing `subgid` fixture content suggests the failure may be induced by filesystem behavior or write path setup rather than record semantics.
- **Study notes**:
  - Inspect harness setup for creation/permissions of `/etc/subgid` and temp file `/etc/subgid+`.

### FILE: `sources/base-system/shadow/tests/failures/userdel/15_userdel_rename_subgid_failure/data/userdel.err`
- **Purpose**: Golden stderr output for the negative test.
- **Important symbols/config**:
  - `rename FAILURE /etc/subgid+ /etc/subgid`
  - `userdel: failure while writing changes to /etc/subgid`
- **Dependencies**:
  - Depends on low-level file update strategy: write temp file then `rename()` into place.
- **Integration role**:
  - Primary assertion artifact proving failure surfaced at `subgid` commit step and reported to user.
- **Risks**:
  - Message text is brittle across localization or logging changes; tests may fail on wording-only differences.
- **Study notes**:
  - Confirms intended failure point is atomic replace of `subgid`; useful for tracing code path in `userdel` subordinate-ID handling.

