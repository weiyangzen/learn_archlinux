# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/30_chpasswd_locked_passwd/data/chpasswd.err

Source group: `group-007665-a2d577c8d28d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/shadow/tests/usertools/chpasswd-PAM/30_chpasswd_locked_passwd/data/chpasswd.err](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd-PAM/30_chpasswd_locked_passwd/data/chpasswd.err)

- **Purpose:** Golden stderr fixture for a negative `chpasswd` test where `/etc/passwd.lock` already exists but is invalid/stale (no PID), and `chpasswd` must refuse to proceed.
- **Important symbols/configuration:**
  - `"/etc/passwd.lock"`: lockfile target checked before password DB updates.
  - `"without a PID"`: lockfile format/ownership validation failed.
  - `"cannot lock /etc/passwd; try again later."`: expected user-facing failure path.
- **Dependencies:** `shadow`/`chpasswd` lock-handling logic, test harness that captures and compares stderr text, filesystem state setup that pre-creates the bad lockfile.
- **Integration role:** Confirms safe concurrency behavior in the PAM-oriented `chpasswd` test suite: abort instead of writing passwd data when lock state is unsafe.
- **Risks:**
  - Exact string matching is fragile across shadow-utils versions, patches, or localization.
  - Hardcoded `/etc/*` paths assume classic passwd layout.
- **Study notes:** This file encodes expected diagnostics only; root cause and setup details are defined by adjacent test scripts/data in the same case directory.

