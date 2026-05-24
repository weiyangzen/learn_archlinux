# Research: sources/base-system/shadow/tests/log/lastlog/18_lastlog-b/config/etc/gshadow

Source group: `group-006572-594a9ae16d5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/18_lastlog-b/config/etc/group`

- **Purpose**: Group database fixture for test case `18_lastlog-b`; defines system and local groups used during account/lastlog-related test execution.
- **Important symbols/configuration**:
  - Standard `/etc/group` format: `group:passwd:GID:members`.
  - Mix of low GID system groups (`root`, `daemon`, `adm`, etc.) and local groups (`foo` at GID 1000).
  - Explicit supplemental memberships for `foo`/`root` in groups like `adm`, `lp`, `fax`, `floppy`, `users`.
  - `nogroup` with high GID `65534` provides canonical unprivileged fallback.
- **Dependencies**:
  - Must align with `passwd` primary GIDs and `gshadow` entries for group names and membership semantics.
  - Consumed by libc/NSS and shadow tools in tests.
- **Integration role**:
  - Establishes group-resolution behavior and supplemental group state against which test actions run.
  - Enables validation of user/group consistency scenarios in this fixture.
- **Risks**:
  - Divergence from `gshadow` (e.g., member/admin mismatches) can create ambiguous expected outcomes.
  - Legacy/debian-like static IDs can be environment-sensitive if tests accidentally read host NSS data.
- **Study notes**:
  - Compare each group with `gshadow` for admin/member parity.
  - Track users with many supplemental groups (`foo`) as likely edge-case drivers.

---

### FILE: `sources/base-system/shadow/tests/log/lastlog/18_lastlog-b/config/etc/gshadow`

- **Purpose**: Secure group metadata fixture paired with `/etc/group` for the same test case.
- **Important symbols/configuration**:
  - `/etc/gshadow` format: `group:passwd:admins:members`.
  - Most groups locked with `*`; `crontab` and `Debian-exim` use `x` placeholder.
  - Notable admin/member assignments: `sys` admin `root`; `adm` admins `root,foo`; `fax` has both admin/member `foo`; `tty` includes `foo` only in members.
- **Dependencies**:
  - Should correspond to `/etc/group` group names and intended membership model.
  - Used by shadow/group-management utilities for privileged group edits and membership checks.
- **Integration role**:
  - Adds privilege-sensitive group state beyond `/etc/group`, useful for testing behavior when admin/member fields differ.
- **Risks**:
  - Inconsistencies with `/etc/group` (e.g., `tty` member present here but absent there; `users` member `foo` in group file but empty here) may be intentional but can be misread as data errors.
  - Parsers must handle `*` vs `x` correctly.
- **Study notes**:
  - Treat cross-file mismatches as potential test vectors, not automatically defects.
  - Validate tooling behavior for admin-only vs member-only entries.

---

### FILE: `sources/base-system/shadow/tests/log/lastlog/18_lastlog-b/config/etc/passwd`

- **Purpose**: User account fixture defining identities, UIDs/GIDs, homes, and login shells.
- **Important symbols/configuration**:
  - `/etc/passwd` format: `user:passwd:UID:GID:GECOS:home:shell`.
  - Includes system accounts plus local users `foo` (1000), `bar` (1001), `baz` (1002).
  - Service shells mostly `/bin/sh`; `Debian-exim` uses `/bin/false`; `root` uses `/bin/bash`.
  - `nobody` mapped to UID/GID `65534`.
- **Dependencies**:
  - UID/usernames must match `shadow`; primary GIDs should map to `group`.
  - Home/shell values may affect test behavior if commands invoke login/session logic.
- **Integration role**:
  - Primary identity source for account lookup in the fixture; anchors joins with `shadow` and group files.
- **Risks**:
  - Missing group entries for any primary GID or username mismatch with `shadow` would break assumptions.
  - Non-login/service shells can alter observable behavior in auth/session tests.
- **Study notes**:
  - Verify one-to-one user coverage with `shadow` (`bar`, `foo`, `baz` included).
  - Pay attention to mix of enabled system accounts and locked local accounts.

---

### FILE: `sources/base-system/shadow/tests/log/lastlog/18_lastlog-b/config/etc/shadow`

- **Purpose**: Password aging/authentication fixture for users in this test environment.
- **Important symbols/configuration**:
  - `/etc/shadow` format: `user:hash:lastchg:min:max:warn:inactive:expire:flag`.
  - `root` has an MD5-style hash (`$1$...`), indicating a set password.
  - Most service accounts use `*` (non-login password field).
  - `bar`, `Debian-exim`, `foo`, `baz` use `!` (locked password).
  - Aging policy mostly uniform: `min=0`, `max=99999`, `warn=7`.
- **Dependencies**:
  - Must align exactly with `/etc/passwd` usernames.
  - Used by PAM/shadow utilities and any test logic touching authentication or account lock state.
- **Integration role**:
  - Defines which accounts are password-authenticatable vs locked/disabled under the fixture.
- **Risks**:
  - Real hash material for `root` in test data can be sensitive if reused elsewhere.
  - Different semantics of `*` vs `!` may produce distinct behavior across tools; tests must assert intentionally.
- **Study notes**:
  - Distinguish “no valid password” (`*`) from “explicitly locked” (`!`) when interpreting outcomes.
  - Uniform aging fields suggest lock-state differences are the primary variable in this fixture.

