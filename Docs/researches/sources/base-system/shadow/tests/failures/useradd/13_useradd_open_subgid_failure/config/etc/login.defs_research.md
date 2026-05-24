# Research: sources/base-system/shadow/tests/failures/useradd/13_useradd_open_subgid_failure/config/etc/login.defs

Source group: `group-005512-69f117ed5ddb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/useradd/13_useradd_open_subgid_failure/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `useradd` failure test scenario.
- **Important symbols/config:** Standard system groups with fixed GIDs (`root:0`, `users:100`, `nogroup:65534`, etc.); no extra members listed.
- **Dependencies:** Must stay consistent with `/etc/gshadow` group names and GIDs referenced by `/etc/passwd` primary group IDs.
- **Integration role:** Provides group DB state before invoking `useradd` in the test harness.
- **Risks:** Drift from paired files (`gshadow`, `passwd`) can cause failures unrelated to the intended `subgid` failure path.
- **Study notes:** Appears Debian-like minimal system-group set used to keep noise low in negative-path tests.

### `sources/base-system/shadow/tests/failures/useradd/13_useradd_open_subgid_failure/config/etc/gshadow`
- **Purpose:** Shadow group counterpart to `group` for group-password/admin/member metadata.
- **Important symbols/config:** Mostly locked entries (`*`), with `crontab` and `Debian-exim` using `x`; empty admin/member fields throughout.
- **Dependencies:** Must align 1:1 by group name with `/etc/group`.
- **Integration role:** Ensures tools that consult `gshadow` do not fail for unrelated reasons during `useradd` execution.
- **Risks:** Name mismatches with `/etc/group` can change failure mode.
- **Study notes:** Minimal content suggests fixture is focused on existence/parse validity, not group administration behavior.

### `sources/base-system/shadow/tests/failures/useradd/13_useradd_open_subgid_failure/config/etc/login.defs`
- **Purpose:** Global `shadow` policy config used by `useradd` and related tools.
- **Important symbols/config:**  
  `UID_MIN 1000`, `UID_MAX 60000`; `GID_MIN 100`, `GID_MAX 60000`; `USERGROUPS_ENAB yes`; password-aging defaults; path/env defaults.
- **Dependencies:** Read by `useradd`; interacts with account DB files (`passwd`, `group`, `shadow`, subordinate ID files).
- **Integration role:** Defines default ID allocation and account-creation behavior in the test environment.
- **Risks:** If these ranges/policies change, test outcomes may shift (different UID/GID assignment paths).
- **Study notes:** Mostly stock Debian-style `login.defs`; only a subset is likely relevant to this specific failure test.

### `sources/base-system/shadow/tests/failures/useradd/13_useradd_open_subgid_failure/config/etc/passwd`
- **Purpose:** Baseline user account DB fixture.
- **Important symbols/config:** System users plus `nobody` and `Debian-exim`; no regular UID>=1000 users present.
- **Dependencies:** Primary GIDs must exist in `/etc/group`; shadow entries must exist in `/etc/shadow`.
- **Integration role:** Starting account state for `useradd` user/UID selection and collision checks.
- **Risks:** Inconsistencies with `shadow` or `group` can produce unrelated account-db failures.
- **Study notes:** Sparse, deterministic dataset helps isolate the target failure path.

### `sources/base-system/shadow/tests/failures/useradd/13_useradd_open_subgid_failure/config/etc/shadow`
- **Purpose:** Password-aging/authentication metadata for users in `passwd`.
- **Important symbols/config:** `root` has an MD5-hash-style entry (`$1$...`); most system users locked (`*`); `Debian-exim` disabled (`!`); common aging values.
- **Dependencies:** Must align by username with `/etc/passwd`.
- **Integration role:** Keeps account DB complete so `useradd` test focuses on subordinate-ID behavior rather than missing shadow records.
- **Risks:** Username mismatch or malformed fields can divert failure cause.
- **Study notes:** Fixture emphasizes structural validity over security realism.

### `sources/base-system/shadow/tests/failures/useradd/13_useradd_open_subgid_failure/config/etc/subgid`
- **Purpose:** Subordinate GID mapping file fixture for namespace-related account setup.
- **Important symbols/config:** Empty file (no mappings).
- **Dependencies:** Used with `/etc/subuid`; consumed by `useradd` subordinate ID logic when enabled.
- **Integration role:** Critical to this test case name (`open_subgid_failure`); content itself is empty, so failure likely depends on open/access path behavior in harness or environment.
- **Risks:** Ambiguity: empty-but-present differs from missing/unreadable; test harness details determine actual trigger.
- **Study notes:** Treat as intentionally minimal input to exercise file-open/error handling branch.

### `sources/base-system/shadow/tests/failures/useradd/13_useradd_open_subgid_failure/config/etc/subuid`
- **Purpose:** Subordinate UID mapping companion file.
- **Important symbols/config:** Empty file (no mappings).
- **Dependencies:** Companion to `subgid`; both are part of subordinate ID allocation flow.
- **Integration role:** Provides symmetric subordinate-ID fixture state while test focuses on `subgid` open failure path.
- **Risks:** If parser/allocator behavior depends on existing mappings, empty state may alter branch coverage versus populated fixtures.
- **Study notes:** Useful control file to compare with other tests where `subuid/subgid` are populated or absent.

