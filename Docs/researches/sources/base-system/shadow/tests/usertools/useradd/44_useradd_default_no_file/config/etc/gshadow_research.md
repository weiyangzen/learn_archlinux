# Research: sources/base-system/shadow/tests/usertools/useradd/44_useradd_default_no_file/config/etc/gshadow

Source group: `group-007870-5091e65637f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/44_useradd_default_no_file/config/etc/group`

- **Purpose**: Seed `/etc/group` fixture for a `useradd` test scenario; defines baseline group namespace before test actions.
- **Important symbols/config**:
  - Canonical group format: `name:x:GID:members`.
  - Includes core system groups (`root`, `daemon`, `bin`, etc.), service groups (`www-data`, `Debian-exim`), and generic user groups (`users`, `nogroup`).
  - Notable IDs: `users` at `100`, `nogroup` at `65534`, extra service groups at `101/102`.
- **Dependencies**:
  - Must align with `gshadow` group names.
  - GIDs should match primary GIDs referenced in `passwd` where applicable.
- **Integration role**:
  - Provides the group-resolution context for `useradd` behavior (group existence, default group assignment, collision checks).
- **Risks**:
  - Distro-specific baseline (Debian-like group set) may hide portability issues.
  - If names/GIDs drift from companion files, test failures may be misleading (fixture inconsistency vs. product bug).
- **Study notes**:
  - Verify whether test assertions depend on exact numeric GIDs vs. only group presence.
  - Check if `useradd` is expected to auto-create groups or reuse existing ones in this fixture.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/44_useradd_default_no_file/config/etc/gshadow`

- **Purpose**: Secure-group fixture paired with `/etc/group`, controlling administrative/member metadata and group password state.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - Most groups use `*` (locked/no usable password); `crontab` and `Debian-exim` use `x`.
- **Dependencies**:
  - Group name set must stay in sync with `/etc/group`.
  - `shadow` tools typically require both files for consistent updates/locking semantics.
- **Integration role**:
  - Supports tests that exercise shadow-aware group handling during account/group operations.
- **Risks**:
  - `*` vs `x` semantics can affect behavior paths in tooling; mixed patterns may be intentional but easy to misread.
  - Missing or mismatched entries relative to `/etc/group` can trigger integrity-check failures unrelated to `useradd` defaults.
- **Study notes**:
  - Confirm whether this test actually inspects `gshadow` contents or just requires file presence.
  - Track which groups are expected to be mutable during test execution.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/44_useradd_default_no_file/config/etc/passwd`

- **Purpose**: Baseline account database fixture for the test environment.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:GECOS:home:shell`.
  - Contains standard system accounts plus `Debian-exim`.
  - Notable account traits:
    - `root` uses `/bin/bash`.
    - Many service users use `/bin/sh`.
    - `Debian-exim` shell is `/bin/false`.
    - `nobody` uses UID/GID `65534`.
- **Dependencies**:
  - Usernames should have corresponding entries in `shadow`.
  - Primary GIDs should exist in `/etc/group`.
- **Integration role**:
  - Defines pre-existing UID/GID space and account namespace that `useradd` must honor when selecting defaults/next IDs.
- **Risks**:
  - Sparse account set may not cover edge UID allocation boundaries.
  - Debian-oriented service users can bias expectations in non-Debian environments.
- **Study notes**:
  - Check whether test validates chosen UID/GID numerically or just creation success.
  - Inspect how absence of additional config influences `useradd` defaults against this account baseline.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/44_useradd_default_no_file/config/etc/shadow`

- **Purpose**: Password-aging/authentication fixture paired with `/etc/passwd`.
- **Important symbols/config**:
  - Format: `user:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-style hash (`$1$...`), most service accounts are locked with `*`, `Debian-exim` uses `!`.
  - Common aging policy in fixture: `min=0`, `max=99999`, `warn=7`.
- **Dependencies**:
  - Username set must match `/etc/passwd`.
  - Password lock markers (`*`, `!`) interact with auth/account-management logic in shadow utilities.
- **Integration role**:
  - Enables realistic account state when `useradd` creates/modifies entries and shadow tools validate file coherence.
- **Risks**:
  - Legacy hash format for `root` is weak by modern standards (acceptable in fixture, risky if reused outside tests).
  - Inconsistent lock marker interpretation (`*` vs `!`) could impact behavior in edge cases.
- **Study notes**:
  - Confirm whether this test checks aging/default fields for newly added users when no config file is present.
  - Validate that newly created account entries maintain passwd/shadow parity.

