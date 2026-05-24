# Research: sources/base-system/shadow/tests/chroot/pwck/01_pwck--root/config/etc/gshadow

Source group: `group-004730-632e9be34c63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/pwck/01_pwck--root/config/etc/group`
- **Purpose**: Group database fixture for a `pwck --root` chroot test environment; provides a realistic Debian-like `/etc/group`.
- **Important symbols/configuration**:
  - Format: `group_name:passwd_placeholder:GID:members`.
  - Core IDs: `root` (`GID 0`), `users` (`100`), `nogroup` (`65534`), `Debian-exim` (`102`), `crontab` (`101`).
  - Mostly empty membership lists, indicating system-group-centric fixture.
- **Dependencies**: Parsed by libc/NSS and shadow tools; cross-referenced by `/etc/passwd` GID fields.
- **Integration role**: Supplies group/GID namespace that user entries in `passwd` depend on (for primary group resolution inside test chroot).
- **Risks / edge cases**:
  - Many groups have no corresponding user entries (normal for system groups, but can hide accidental orphaning).
  - `group` password field is `x` (expects gshadow-backed secret handling).
- **Study notes**:
  - Check primary GIDs referenced in `passwd` exist here (`0,1,2,...,102,65534`).
  - If this case later touches `grpck`, this file must stay aligned with `gshadow` names.

---

### FILE: `sources/base-system/shadow/tests/chroot/pwck/01_pwck--root/config/etc/gshadow`
- **Purpose**: Secure group database companion for `group`; completes chroot identity files.
- **Important symbols/configuration**:
  - Format: `group_name:group_password:admins:members`.
  - Most entries use `*` (no group password login path).
  - `crontab` and `Debian-exim` use `x` in password field (unusual vs `*`, likely fixture-specific).
- **Dependencies**: Must stay name-synchronized with `/etc/group`; consumed by shadow/group-management utilities.
- **Integration role**: Not central to `pwck` logic, but required for coherent `/etc` identity state in test root.
- **Risks / edge cases**:
  - Divergence from `group` would matter for `grpck`/group tooling even if `pwck` passes.
  - Nonstandard `x` values may be intentional but can trigger stricter validation in some tool paths.
- **Study notes**:
  - Verify 1:1 name coverage against `group`.
  - Confirm whether test intent is “valid baseline” or “contains tolerated irregularities.”

---

### FILE: `sources/base-system/shadow/tests/chroot/pwck/01_pwck--root/config/etc/passwd`
- **Purpose**: User account database fixture used by `pwck` under chroot.
- **Important symbols/configuration**:
  - Format: `name:passwd_placeholder:UID:GID:GECOS:home:shell`.
  - Includes superuser `root` (`UID/GID 0`) and service users (`daemon`, `www-data`, `Debian-exim`, etc.).
  - `nobody` uses `UID/GID 65534`; maps to `nogroup` from `group`.
  - Service shells mostly `/bin/sh`; mail agent user uses `/bin/false`.
- **Dependencies**:
  - Must align with `/etc/shadow` usernames.
  - GIDs must exist in `/etc/group`.
  - Shell/home paths are filesystem-dependent if runtime checks go beyond syntax.
- **Integration role**: Primary input for `pwck` consistency checks (structure + account-level integrity).
- **Risks / edge cases**:
  - Missing common users/groups is acceptable in fixture context but can affect assumptions in other tests.
  - If chroot lacks listed shells (`/bin/bash`, `/bin/sh`), some checks/tools may report warnings depending on flags/tool behavior.
- **Study notes**:
  - Cross-check exact username parity with `shadow`.
  - Validate UID/GID uniqueness expectations are test-compatible.

---

### FILE: `sources/base-system/shadow/tests/chroot/pwck/01_pwck--root/config/etc/shadow`
- **Purpose**: Secure password-aging fixture paired with `passwd` for `pwck` validation.
- **Important symbols/configuration**:
  - Format: `name:password:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-style hash (`$1$...`) and aging values (`0:99999:7` pattern).
  - Most system users use `*` (locked/no password auth); `Debian-exim` uses `!` (explicitly locked).
- **Dependencies**: Username set must match `passwd`; parsed by shadow library/tooling.
- **Integration role**: Core counterpart file for `pwck` account consistency checks in chroot.
- **Risks / edge cases**:
  - Historic hash format (MD5) is weak by modern policy, but fine as deterministic test data.
  - Aging numbers are old/static; tests should avoid coupling to wall-clock-sensitive interpretation.
- **Study notes**:
  - Confirm one-to-one mapping with `passwd` users: `root...Debian-exim`.
  - Distinguish lock semantics (`*` vs `!`) if testing behavior beyond structural validity.

