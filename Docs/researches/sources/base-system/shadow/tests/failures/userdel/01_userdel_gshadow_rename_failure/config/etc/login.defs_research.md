# Research: sources/base-system/shadow/tests/failures/userdel/01_userdel_gshadow_rename_failure/config/etc/login.defs

Source group: `group-005524-7cea7fd924ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/userdel/01_userdel_gshadow_rename_failure/config/etc/group`
- **Purpose:** Group database fixture for a `userdel` failure scenario; provides baseline `/etc/group` state before test execution.
- **Important symbols/config:** Standard system groups plus `foo:x:1000:foo` as the target user’s primary group with `foo` listed as a member.
- **Dependencies:** Must align with `passwd` (GID mapping), `gshadow` (same group names/order semantics), and test harness file-setup logic.
- **Integration role:** `userdel` uses this file when removing `foo`; group membership and primary group cleanup behavior are validated against it.
- **Risks:** Inconsistency with `gshadow` or `passwd` can cause failures unrelated to rename handling; static UID/GID assumptions may break if fixture is edited partially.
- **Study notes:** Verify how the harness mounts/copies this file and whether it expects exact entry ordering or only content equivalence.

## `sources/base-system/shadow/tests/failures/userdel/01_userdel_gshadow_rename_failure/config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `/etc/group`, central to this specific rename-failure test.
- **Important symbols/config:** Most entries use `*` (locked/no group password), `crontab`/`Debian-exim` use `x`, and `foo:*::foo` mirrors group membership.
- **Dependencies:** Must stay synchronized with `/etc/group` entries; `userdel`/shadow internals update both files as an atomic-ish operation.
- **Integration role:** The test name indicates failure on `gshadow` rename; this file is the direct target of the failing path.
- **Risks:** If names/members differ from `/etc/group`, test signal is ambiguous (data-integrity bug vs rename-path bug).
- **Study notes:** Inspect nearby test driver for how rename failure is induced (permissions, immutable file, directory write denial, or injected fault).

## `sources/base-system/shadow/tests/failures/userdel/01_userdel_gshadow_rename_failure/config/etc/login.defs`
- **Purpose:** Policy/config fixture for shadow tools; defines runtime behavior defaults during the test.
- **Important symbols/config:** `MAIL_DIR`, `USERGROUPS_ENAB yes`, UID/GID ranges, login/aging defaults; many options are comments or PAM-obsoleted.
- **Dependencies:** Parsed by shadow utilities (`useradd/usermod/userdel` family) and indirectly by test harness environment.
- **Integration role:** Provides deterministic config context so failure behavior is tested without host-specific `/etc/login.defs`.
- **Risks:** Large file with many unrelated knobs can hide accidental behavior changes if defaults are modified; `USERGROUPS_ENAB` is especially relevant to user/group deletion flow.
- **Study notes:** For this case, focus on directives that affect `userdel` side effects (`USERGROUPS_ENAB`, mail spool handling) rather than login-only settings.

## `sources/base-system/shadow/tests/failures/userdel/01_userdel_gshadow_rename_failure/config/etc/passwd`
- **Purpose:** Account database fixture containing system users plus test subject `foo`.
- **Important symbols/config:** `foo:x:1000:1000::/home/foo:/bin/false`; primary group is `1000`, matching `/etc/group`; many service accounts are present for realism.
- **Dependencies:** Must match `shadow` by username and account lifecycle fields; must match `group` by primary GID.
- **Integration role:** `userdel foo` consumes this entry and drives corresponding removals/updates in `shadow`, `group`, and `gshadow`.
- **Risks:** If `foo` UID/GID or shell/home values are changed inconsistently, test may fail for setup reasons rather than rename-failure behavior.
- **Study notes:** Confirm whether harness asserts only account removal or also validates preservation of non-target accounts.

## `sources/base-system/shadow/tests/failures/userdel/01_userdel_gshadow_rename_failure/config/etc/shadow`
- **Purpose:** Secure password-aging fixture paired with `/etc/passwd`.
- **Important symbols/config:** `foo:!:` and `Debian-exim:!:` indicate locked accounts; aging fields are populated consistently across entries.
- **Dependencies:** Username set must match `passwd`; shadow toolchain updates/removes entries during `userdel`.
- **Integration role:** Ensures `userdel` has a valid shadow backend while the test focuses on `gshadow` rename failure handling.
- **Risks:** Desynchronization with `passwd` can produce misleading failures (missing shadow entry) that mask intended rename-path assertions.
- **Study notes:** Check whether the failure test expects rollback/partial-update behavior in `shadow` when `gshadow` rename fails.

