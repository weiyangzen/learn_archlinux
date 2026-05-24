# Research: sources/base-system/shadow/tests/cktools/grpck/17_grpck_duplicate_entry_gshadow/config/etc/gshadow

Source group: `group-004886-7f82b61c874a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/17_grpck_duplicate_entry_gshadow/config/etc/group`

- **Purpose**: Baseline group database for a `grpck` test case targeting duplicate entries in `gshadow`.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) with conventional GIDs.
  - `foo:x:1000:daemon` appears once here, with `daemon` as member.
  - `crontab` and `Debian-exim` exist, matching expected service accounts.
- **Dependencies**:
  - Must be cross-validated against `etc/gshadow` by `grpck`.
  - Group names should align with users in `etc/passwd` where membership/user existence checks are relevant.
- **Integration role**:
  - Acts as the authoritative non-shadow group list; `grpck` compares it to shadow-group metadata.
- **Risks/edge conditions**:
  - Any mismatch or duplication in `gshadow` for the same group name should be detected relative to this file.
  - `foo` membership differs from one of the `gshadow` `foo` entries, creating intentional inconsistency pressure.
- **Study notes**:
  - This file itself has no duplicate group names; it is the control side of the test.

---

### FILE: `sources/base-system/shadow/tests/cktools/grpck/17_grpck_duplicate_entry_gshadow/config/etc/gshadow`

- **Purpose**: Primary fault-injection file for this scenario; tests how `grpck` handles duplicate `gshadow` entries.
- **Important symbols/config**:
  - Two entries for `foo`:
    - `foo:*::daemon`
    - `foo:*::bin`
  - This is a direct duplicate-name condition in `gshadow`.
  - Most other groups use `*` as locked group password; `crontab` and `Debian-exim` use `x`.
- **Dependencies**:
  - Must map 1:1 by group name to `etc/group` in normal operation.
  - Member usernames (`daemon`, `bin`) should exist in `etc/passwd`.
- **Integration role**:
  - Drives the expected `grpck` failure/warning path for duplicate shadow-group records.
- **Risks/edge conditions**:
  - Duplicate `foo` can produce ambiguous membership resolution.
  - If parser behavior is first-match/last-match dependent, diagnostics may vary if ordering changes.
- **Study notes**:
  - This is likely the exact trigger under test: duplicate entry in `gshadow` while `group` remains singular.

---

### FILE: `sources/base-system/shadow/tests/cktools/grpck/17_grpck_duplicate_entry_gshadow/config/etc/passwd`

- **Purpose**: User database fixture backing identity and membership checks during `grpck` validation.
- **Important symbols/config**:
  - Contains users referenced by group memberships, including `daemon`, `bin`, and `foo` (UID/GID 1000).
  - System/service users align with groups present in `etc/group`/`etc/gshadow`.
- **Dependencies**:
  - Used indirectly when validating that listed group members are valid usernames.
  - Paired with `etc/shadow` for account password metadata completeness.
- **Integration role**:
  - Ensures duplicate-`gshadow` behavior is isolated from unrelated “unknown user” errors.
- **Risks/edge conditions**:
  - If referenced users were missing, test results could be confounded by extra validation failures.
- **Study notes**:
  - Fixture appears intentionally consistent with group member names, so focus remains on duplicate `foo` in `gshadow`.

---

### FILE: `sources/base-system/shadow/tests/cktools/grpck/17_grpck_duplicate_entry_gshadow/config/etc/shadow`

- **Purpose**: Completes account fixture set so user records are structurally valid during tool execution.
- **Important symbols/config**:
  - Standard shadow format entries for all `passwd` users.
  - Locked/service-style passwords (`*` or `!`) for non-login/service accounts.
- **Dependencies**:
  - Complements `etc/passwd`; keeps account state realistic for check tools that may load full NSS-like datasets.
- **Integration role**:
  - Support file to prevent unrelated account-data errors while testing group-shadow consistency.
- **Risks/edge conditions**:
  - Stale or malformed shadow entries could distract from `grpck` target behavior, but current data looks structurally valid.
- **Study notes**:
  - Not the fault source in this case; it stabilizes the test environment around the `gshadow` duplication condition.

