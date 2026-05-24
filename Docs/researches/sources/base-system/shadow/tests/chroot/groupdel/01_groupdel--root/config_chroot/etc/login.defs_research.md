# Research: sources/base-system/shadow/tests/chroot/groupdel/01_groupdel--root/config_chroot/etc/login.defs

Source group: `group-004697-732862868e25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/groupdel/01_groupdel--root/config_chroot/etc/group`
- **Purpose:** Group database fixture for `groupdel --root` chroot tests.
- **Important symbols/config:** Standard system groups plus test-specific `myuser:x:424242:`; `nogroup` at `65534`; mixed low system GIDs and high test GID.
- **Dependencies:** Must stay aligned with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role:** Primary file mutated by `groupdel`; test likely validates deletion behavior and safety checks inside alternate root.
- **Risks/study notes:** Deleting `myuser` group should interact with `/etc/passwd` user `myuser` (primary GID 424242). Any name/GID drift vs `gshadow` will cause inconsistent state or test failures.

### `sources/base-system/shadow/tests/chroot/groupdel/01_groupdel--root/config_chroot/etc/gshadow`
- **Purpose:** Secure group database companion fixture for chrooted group management tests.
- **Important symbols/config:** One entry per group from `/etc/group`; mostly locked (`*`) or placeholder (`x`) passwords; no listed admins/members.
- **Dependencies:** Must mirror `/etc/group` group names exactly; consumed by shadow tools when updating/deleting groups.
- **Integration role:** `groupdel` should remove corresponding entries here when deleting a group in chroot.
- **Risks/study notes:** Any mismatch with `/etc/group` can surface as partial deletion or integrity errors; this file is critical for validating dual-file update semantics.

### `sources/base-system/shadow/tests/chroot/groupdel/01_groupdel--root/config_chroot/etc/login.defs`
- **Purpose:** Baseline shadow/login policy config available inside test chroot.
- **Important symbols/config:** `GID_MIN/GID_MAX` (1000–60000), `UID_MIN/UID_MAX`, `USERGROUPS_ENAB yes`, auth/logging defaults, PATH defaults.
- **Dependencies:** Parsed by shadow utilities for policy/default behaviors (mostly user/group creation policy, not direct group deletion data).
- **Integration role:** Provides realistic environment so tests run with distro-like defaults rather than minimal synthetic config.
- **Risks/study notes:** Most options are PAM-obsoleted and likely irrelevant to `groupdel`; still useful to prevent unexpected parser/path behavior during chroot execution.

### `sources/base-system/shadow/tests/chroot/groupdel/01_groupdel--root/config_chroot/etc/passwd`
- **Purpose:** User account fixture tied to group-deletion constraints.
- **Important symbols/config:** `myuser:x:424242:424242` binds user primary group to test group; `testsuite::424243:424243` exists with empty password field and no matching group entry in `/etc/group`.
- **Dependencies:** Primary GIDs must map to `/etc/group`; shadow-enabled accounts should typically have `/etc/shadow` entries.
- **Integration role:** `groupdel` safety logic checks whether target group is a primary group for any user; this file drives that decision.
- **Risks/study notes:** Potential intentional inconsistency (`testsuite` missing from shadow/group) may test resilience, but can also create ambiguous failure causes if not expected by the harness.

### `sources/base-system/shadow/tests/chroot/groupdel/01_groupdel--root/config_chroot/etc/shadow`
- **Purpose:** Secure password/aging fixture for users in chroot test environment.
- **Important symbols/config:** Entries for most users including `myuser`; locked system accounts with `*`/`!`; no `testsuite` entry.
- **Dependencies:** Should correspond to `/etc/passwd` for shadow-managed users.
- **Integration role:** Not the primary `groupdel` target, but part of a realistic account DB set used by shadow tools in chroot.
- **Risks/study notes:** Missing `testsuite` shadow record is a notable divergence; likely tolerated in this fixture but worth tracking when diagnosing unrelated auth/account-tool behavior during test runs.

