# Research: sources/base-system/shadow/tests/chroot/pwunconv/01_pwunconv--root/config/etc/gshadow

Source group: `group-004740-81e9e523b939`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/pwunconv/01_pwunconv--root/config/etc/group`
- **Purpose:** Baseline `/etc/group` for the `pwunconv` chroot test case; defines group names, GIDs, and members in classic group database format.
- **Important symbols/configuration:** `name:passwd:GID:members`; most entries use `x` (group secret stored in `/etc/gshadow`), numeric GIDs include system range (`0..102`) and `65534` (`nogroup`).
- **Dependencies:** Paired with `/etc/gshadow` for password/admin/member metadata; user primary/supplementary group references should align with `/etc/passwd`.
- **Integration role:** Provides the public group map that `pwunconv`-related account tooling must preserve while converting account/password data; sanity anchor for group consistency checks in the chroot fixture.
- **Risks:** Potential mismatch with `/etc/gshadow` entries; legacy distro-specific groups may hide portability assumptions; missing explicit members means tests rely mainly on primary GIDs from `/etc/passwd`.
- **Study notes:** `crontab` and `Debian-exim` exist with GIDs `101/102`, matching Debian-like fixture conventions.

### FILE: `sources/base-system/shadow/tests/chroot/pwunconv/01_pwunconv--root/config/etc/gshadow`
- **Purpose:** Secure group database companion for the same test fixture.
- **Important symbols/configuration:** `name:passwd:admins:members`; `*` means no usable group password, `x` (for `crontab`, `Debian-exim`) indicates password is in `/etc/group` field conventionally.
- **Dependencies:** Must stay entry-for-entry consistent with `/etc/group`; consumed by shadow/group utilities when handling privileged group metadata.
- **Integration role:** Lets the test exercise behavior when both group and gshadow exist, including mixed `*`/`x` password markers.
- **Risks:** Any entry drift from `/etc/group` can break group database validation; ambiguous historical semantics of `x` vs `*` can affect tool behavior across implementations.
- **Study notes:** No admins/members listed in fields 3/4, so this fixture focuses on structural compatibility rather than membership management.

### FILE: `sources/base-system/shadow/tests/chroot/pwunconv/01_pwunconv--root/config/etc/passwd`
- **Purpose:** Public account database for the chroot test, with login names, UIDs/GIDs, gecos, homes, and shells.
- **Important symbols/configuration:** `name:passwd:UID:GID:GECOS:home:shell`; password field is `x` for all accounts (actual credential in `/etc/shadow`), includes service users and `nobody` (`65534`).
- **Dependencies:** Credential status in `/etc/shadow`; group IDs must resolve in `/etc/group`; shell paths and home dirs are part of account semantics used by tools.
- **Integration role:** Primary target for `pwunconv` outcome validation (moving password data from shadow back into passwd while retaining account metadata).
- **Risks:** Service accounts use `/bin/sh` or `/bin/false`; tests may assume these paths exist in chroot; missing some groups for listed primary GIDs would be a fixture error.
- **Study notes:** Root uses `/bin/bash`; many daemon accounts are non-login style by convention but represented in classic Debian-like defaults.

### FILE: `sources/base-system/shadow/tests/chroot/pwunconv/01_pwunconv--root/config/etc/shadow`
- **Purpose:** Secure password-aging database paired with `/etc/passwd`, central to `pwunconv` behavior.
- **Important symbols/configuration:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `*` indicates locked/non-password login, `!` (Debian-exim) indicates disabled password, root has an MD5-crypt hash (`$1$...`).
- **Dependencies:** Account names must match `/etc/passwd`; shadow utilities parse aging fields (`0:99999:7`) and lock markers.
- **Integration role:** Source of password fields that `pwunconv` should fold back into `/etc/passwd` (and typically remove/stop using shadow in that operation).
- **Risks:** MD5-crypt is weak by modern standards (acceptable in fixture, risky in real systems); malformed aging values would cause parser/tool failures.
- **Study notes:** Uniform aging policy across accounts simplifies expected test diffs, with root as the only account carrying a real hash.

