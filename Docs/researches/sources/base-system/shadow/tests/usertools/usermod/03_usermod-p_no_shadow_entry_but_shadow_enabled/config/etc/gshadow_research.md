# Research: sources/base-system/shadow/tests/usertools/usermod/03_usermod-p_no_shadow_entry_but_shadow_enabled/config/etc/gshadow

Source group: `group-008026-9655a754ba9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Group database fixture for a `usermod` test scenario where shadow support is enabled.
- **Important symbols/config:**
  - Standard `/etc/group` format: `name:passwd_field:gid:members`.
  - `foo:x:1000:` defines primary group `foo` (GID 1000).
  - `users:x:100:foo`, `adm:x:4:root,foo`, `lp:x:7:foo,root`, etc. give `foo` supplemental memberships.
- **Dependencies:** Must align with `passwd` for GID references (notably `foo` user uses GID 1000 in `passwd`).
- **Integration role:** Provides nontrivial group membership state so `usermod` behavior can be checked without relying on empty/minimal group files.
- **Risks:** Group membership here is not fully mirrored in `gshadow` (intentional or fixture drift), which can affect tools that read `gshadow` preferentially.
- **Study notes:** Track whether test assertions depend on `/etc/group` only or require `/etc/gshadow` consistency.

### `config/etc/gshadow`
- **Purpose:** Shadowed group database fixture accompanying `/etc/group`.
- **Important symbols/config:**
  - `/etc/gshadow` format: `name:passwd:admins:members`.
  - Most entries use `*` (no direct group password); `crontab` and `Debian-exim` use `x`.
  - `foo:*::` exists as group-shadow record for group `foo`.
- **Dependencies:** Coupled to `/etc/group` by group name; should typically mirror admin/member lists.
- **Integration role:** Ensures test runs in an environment where both group and gshadow files exist/enabled.
- **Risks:** Several membership/admin mismatches vs `/etc/group` (for example `tty`, `fax`, `cdrom`, `users`) may create ambiguity in behavior depending on lookup path.
- **Study notes:** If failures are membership-related, check NSS/shadow lookup order and whether test utilities sync or ignore `gshadow`.

### `config/etc/passwd`
- **Purpose:** Account database fixture with shadow-enabled password placeholders.
- **Important symbols/config:**
  - All users use `x` in password field, implying real password data is expected in `/etc/shadow`.
  - `foo:x:1000:1000::/home/foo:/bin/false` defines the target non-system user.
  - `Debian-exim` and multiple system accounts provide realistic background population.
- **Dependencies:** Requires matching shadow entries for password operations; primary GID values should exist in `/etc/group`.
- **Integration role:** Establishes the key precondition: user `foo` exists in `passwd`.
- **Risks:** Because `foo` has `x` but no shadow entry (see shadow file), password-modifying operations may fail or trigger account-repair logic.
- **Study notes:** This is the core setup for “no shadow entry but shadow enabled” behavior.

### `config/etc/shadow`
- **Purpose:** Shadow password database fixture intentionally missing the `foo` entry.
- **Important symbols/config:**
  - Standard `/etc/shadow` fields present for most users (`lastchg:min:max:warn...`).
  - `root` has a hash; many system users use `*`/`!` locked markers.
  - **No line for `foo`**, despite `foo` existing in `passwd` with password marker `x`.
- **Dependencies:** Directly tied to `/etc/passwd` user list when shadow is enabled.
- **Integration role:** Creates the exact edge condition this test name describes: shadow-enabled system with a passwd user lacking shadow record.
- **Risks:** Any command expecting strict passwd-shadow parity can error; behavior may vary between “fail hard” vs “create missing shadow entry.”
- **Study notes:** For `usermod -p` analysis, this file is the decisive trigger; confirm whether expected outcome is rejection or auto-repair in the test harness.

