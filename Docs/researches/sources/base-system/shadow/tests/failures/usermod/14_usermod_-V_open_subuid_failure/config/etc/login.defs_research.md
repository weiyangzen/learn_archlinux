# Research: sources/base-system/shadow/tests/failures/usermod/14_usermod_-V_open_subuid_failure/config/etc/login.defs

Source group: `group-005637-b2b051fbc6d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/usermod/14_usermod_-V_open_subuid_failure/config/etc/group`
- **Purpose:** Baseline `/etc/group` dataset for the test fixture; provides group namespace and GID mappings.
- **Important symbols/config:** System groups (`root`, `daemon`, etc.), service groups (`Debian-exim`), and test actor group `foo:x:1000:`.
- **Dependencies:** Consumed by shadow tools (`usermod`, `useradd`, `gpasswd`) and libc NSS `files` lookups.
- **Integration role:** Must stay consistent with `passwd`/`gshadow` (`foo` exists in all three); supports deterministic account-modification behavior in tests.
- **Risks:** Drift across `group` vs `gshadow` membership/admin fields can cause non-target failures.
- **Study notes:** `foo` is isolated with GID 1000, useful for user-focused mutation tests without touching system accounts.

### FILE: `sources/base-system/shadow/tests/failures/usermod/14_usermod_-V_open_subuid_failure/config/etc/gshadow`
- **Purpose:** Secure group database companion to `/etc/group`.
- **Important symbols/config:** Most entries use `*` (no group password); `crontab`, `Debian-exim`, and `foo` use `x` placeholder style.
- **Dependencies:** Parsed by shadow group-management paths when privileged group metadata is needed.
- **Integration role:** Mirrors group names from `/etc/group`; prevents fixture inconsistency during `usermod` test runs.
- **Risks:** Name mismatch with `/etc/group` would break expectations before reaching subuid/subgid-related logic.
- **Study notes:** Empty admin/member lists (`::`) indicate no supplemental memberships are being tested here.

### FILE: `sources/base-system/shadow/tests/failures/usermod/14_usermod_-V_open_subuid_failure/config/etc/login.defs`
- **Purpose:** Global shadow/login policy defaults used by account-management commands in the fixture.
- **Important symbols/config:** `UID_MIN 1000`, `GID_MIN 100`, password aging defaults (`PASS_MAX_DAYS 99999`), logging toggles, `USERGROUPS_ENAB yes`, mail path settings.
- **Dependencies:** Read by shadow utilities (`useradd/usermod/userdel/login` paths), alongside PAM at runtime.
- **Integration role:** Provides deterministic policy context so this failure case is about subid handling, not random host defaults.
- **Risks:** Policy changes here can alter command behavior (UID/GID allocation, warnings, logging), obscuring the intended failure trigger.
- **Study notes:** Comments explicitly mark many options as PAM-obsoleted; useful when separating shadow-native vs PAM-controlled behavior.

### FILE: `sources/base-system/shadow/tests/failures/usermod/14_usermod_-V_open_subuid_failure/config/etc/passwd`
- **Purpose:** Primary user account fixture for the test.
- **Important symbols/config:** Test user `foo:x:1000:1000::/home/foo:/bin/false`; standard system/service users included.
- **Dependencies:** Core input for NSS `files` and all shadow account-editing operations.
- **Integration role:** `foo` aligns with `group`/`shadow` entries, enabling targeted `usermod` operations.
- **Risks:** UID/GID or username mismatch across account files can fail early and mask subuid/subgid-open-path behavior.
- **Study notes:** `foo` has non-login shell and empty GECOS, keeping fixture minimal for account-metadata mutation tests.

### FILE: `sources/base-system/shadow/tests/failures/usermod/14_usermod_-V_open_subuid_failure/config/etc/shadow`
- **Purpose:** Secure password/aging database backing `/etc/passwd`.
- **Important symbols/config:** `foo:!` and `Debian-exim:!` are locked; most system users use `*`; root has hashed password.
- **Dependencies:** Shadow library/utilities for authentication state and aging metadata.
- **Integration role:** Keeps account state coherent during `usermod` execution paths.
- **Risks:** Invalid field formatting or missing entries for users in `passwd` can cause parser/consistency failures unrelated to subid files.
- **Study notes:** Aging fields are uniform, reducing noise in tests that are not about password lifecycle.

### FILE: `sources/base-system/shadow/tests/failures/usermod/14_usermod_-V_open_subuid_failure/config/etc/subgid`
- **Purpose:** Subordinate GID mapping file fixture.
- **Important symbols/config:** File content is empty (no `name:start:count` mappings).
- **Dependencies:** Read by subid-related code paths in shadow tools when subordinate IDs are queried/validated.
- **Integration role:** Provides a controlled “no mappings present” baseline.
- **Risks:** From this snippet alone, emptiness does not prove open failure; failure trigger may depend on permissions/path handling in the harness.
- **Study notes:** Distinguish “empty but readable” from “cannot open” when analyzing this specific failure case.

### FILE: `sources/base-system/shadow/tests/failures/usermod/14_usermod_-V_open_subuid_failure/config/etc/subuid`
- **Purpose:** Subordinate UID mapping file fixture.
- **Important symbols/config:** Empty content; no subordinate UID ranges declared.
- **Dependencies:** Same subid stack as `subgid`, especially in `usermod` operations involving subuids.
- **Integration role:** Baseline input for tests around subuid access/parsing behavior.
- **Risks:** As with `subgid`, open/read failure semantics cannot be inferred from emptiness alone.
- **Study notes:** Investigate harness-level file mode/path setup to confirm why this case is labeled `open_subuid_failure`.

