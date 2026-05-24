# Research: sources/base-system/shadow/tests/usertools/usermod/34_usermod-e_date_no_shadow_entry/config/etc/gshadow

Source group: `group-008147-60cabd09b691`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/34_usermod-e_date_no_shadow_entry/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the `usermod` test case; defines system and local groups before mutation.
- **Important symbols/config**: Standard `name:x:GID:members` format; local test user group `foo:x:1000:` exists; user `foo` appears in multiple supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies**: Must align with `/etc/passwd` primary GIDs and with `/etc/gshadow` group names/order for shadow-group consistency checks.
- **Integration role**: Ensures account-expiry operations are tested without unrelated group-resolution failures.
- **Risks**: Any accidental mismatch with `gshadow` can cause group-db errors that mask the intended “no shadow entry” behavior.
- **Study notes**: Confirm whether test assertions validate that group memberships remain unchanged after `usermod -e` handling.

### `sources/base-system/shadow/tests/usertools/usermod/34_usermod-e_date_no_shadow_entry/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture (`/etc/gshadow`) for group metadata integrity during the test.
- **Important symbols/config**: `group:passwd:admins:members` format; mostly locked (`*`), with a few `x` entries (`crontab`, `Debian-exim`); `foo` appears in member/admin fields for select groups.
- **Dependencies**: Must correspond to `/etc/group` group names and memberships; consumed by shadow-aware account/group utilities.
- **Integration role**: Prevents group-shadow validation from failing first, so test can isolate user expiry behavior.
- **Risks**: Deliberate asymmetries (e.g., member/admin placements) may be fragile across stricter parsers.
- **Study notes**: Check whether this case expects strict or permissive handling of minor `group`/`gshadow` membership differences.

### `sources/base-system/shadow/tests/usertools/usermod/34_usermod-e_date_no_shadow_entry/config/etc/passwd`
- **Purpose**: Primary account database fixture containing the target user `foo`.
- **Important symbols/config**: `foo:oldpass:1000:1000::/home/foo:/bin/false`; password field is non-`x` (traditional passwd-style credential), unlike most system users.
- **Dependencies**: Links to `/etc/group` via GID `1000`; expected to pair with `/etc/shadow` in shadow-enabled flows.
- **Integration role**: Establishes the target principal for `usermod -e` while creating a mixed legacy/shadow state.
- **Risks**: Non-`x` password for `foo` can trigger code paths different from modern fully-shadowed setups.
- **Study notes**: Key condition is that `foo` exists in `passwd`; compare resulting behavior when corresponding shadow record is absent.

### `sources/base-system/shadow/tests/usertools/usermod/34_usermod-e_date_no_shadow_entry/config/etc/shadow`
- **Purpose**: Shadow password/aging fixture intentionally omitting the target user entry.
- **Important symbols/config**: Standard `login:hash:lastchg:min:max:warn:inactive:expire:flag`; contains many system users plus `Debian-exim`, but **no `foo` line**.
- **Dependencies**: Consumed with `/etc/passwd`; inconsistency (`passwd` has `foo`, `shadow` does not) is the core precondition.
- **Integration role**: Drives the specific edge case implied by test name: running `usermod -e <date>` when user lacks a shadow entry.
- **Risks**: Behavior may vary by build options/pam-shadow policy (error vs fallback vs entry creation), making assertions version-sensitive.
- **Study notes**: Focus analysis on whether `usermod` writes expiry to `shadow`, falls back to `passwd`, or fails cleanly with deterministic diagnostics in this inconsistent DB state.

