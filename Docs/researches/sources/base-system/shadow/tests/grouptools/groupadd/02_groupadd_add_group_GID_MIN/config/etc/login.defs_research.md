# Research: sources/base-system/shadow/tests/grouptools/groupadd/02_groupadd_add_group_GID_MIN/config/etc/login.defs

Source group: `group-006016-a87af99d6d3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline group database fixture for the `groupadd` test case focused on `GID_MIN`.
- **Important symbols/config:** Entries are standard `name:x:gid:members`. Existing GIDs are mostly low/system (0–102) plus `nogroup` at `65534`. No group in the configured normal range (`>=1000`).
- **Dependencies:** Must stay aligned with `gshadow` group names and GIDs for realistic tool behavior.
- **Integration role:** Provides the “current state” that `groupadd` scans to choose the next available GID; this layout supports asserting that allocation begins at `GID_MIN` rather than near existing system IDs.
- **Risks:** Any mismatch with `gshadow` or adding a preexisting `>=1000` GID would change expected test behavior.
- **Study notes:** Key observation is the deliberate gap: system groups exist, but user-range group IDs are absent.

### `config/etc/gshadow`
- **Purpose:** Shadow group metadata fixture paired with `/etc/group`.
- **Important symbols/config:** Format is `group:passwd:admins:members`; most groups use `*` (locked/unused group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Name set should mirror `/etc/group`; group management utilities often update both files together.
- **Integration role:** Ensures `groupadd` test runs in an environment with both group databases present, reflecting real shadow-utils behavior.
- **Risks:** Divergence from `/etc/group` can cause failures unrelated to `GID_MIN` logic (false negatives in test intent).
- **Study notes:** For this test, content values are less important than structural consistency with `/etc/group`.

### `config/etc/login.defs`
- **Purpose:** Central policy fixture controlling defaults for shadow tools, including `groupadd`.
- **Important symbols/config:**  
  - `GID_MIN 1000`  
  - `GID_MAX 60000`  
  These are the critical knobs for this case.
- **Dependencies:** Parsed by shadow utilities (`groupadd`, `useradd`, etc.); behavior depends on code paths that read `login.defs`.
- **Integration role:** Defines expected GID allocation floor. In this fixture, it should drive new non-system group IDs to start at `1000`.
- **Risks:** Parser tolerance (whitespace/comments), missing keys, or overridden defaults in test harness could invalidate assumptions.
- **Study notes:** Most file content is contextual noise for this case; prioritize tracing how `groupadd` consumes `GID_MIN/GID_MAX`.

### `config/etc/passwd`
- **Purpose:** Baseline account database fixture for the test environment.
- **Important symbols/config:** Standard `name:x:uid:gid:gecos:home:shell`. System/service users dominate; includes `Debian-exim` with UID/GID `102`, and `nobody` `65534`.
- **Dependencies:** Should correspond with `/etc/shadow` user list and relevant primary groups in `/etc/group`.
- **Integration role:** Not the primary target for `groupadd GID_MIN`, but needed for coherent NSS-style account state in integration-like tests.
- **Risks:** Inconsistencies with `/etc/shadow` may cause setup/tool failures that mask group allocation behavior.
- **Study notes:** Presence of only system-scale IDs reinforces the test’s separation between system IDs and `GID_MIN` policy range.

### `config/etc/shadow`
- **Purpose:** Password-aging/authentication shadow fixture paired with `/etc/passwd`.
- **Important symbols/config:** Format `name:hash:lastchg:min:max:warn:...`; mostly `*`/`!` locked accounts, one hashed root password entry.
- **Dependencies:** Username alignment with `/etc/passwd` is essential.
- **Integration role:** Provides complete account metadata so shadow-utils operate in a realistic environment during tests.
- **Risks:** Any user mismatch with `/etc/passwd` introduces unrelated breakage; embedded hash is test data but should not be treated as production-safe material.
- **Study notes:** This file is mostly environmental scaffolding for the `groupadd` scenario, not a direct driver of `GID_MIN` behavior.

