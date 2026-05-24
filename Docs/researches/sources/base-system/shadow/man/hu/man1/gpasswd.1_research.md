# Research: sources/base-system/shadow/man/hu/man1/gpasswd.1

Source group: `group-004479-14b80c86b417`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/man/hu/man1/chfn.1`
- **Purpose:** Hungarian man page for `chfn`, describing how users edit finger/GECOS profile fields stored in `/etc/passwd`.
- **Important symbols/configuration:** `-f` (full name), `-o` (office room/extra field), `-p` (office phone), `-h` (home phone), `-u` (help), `-v` (version); interactive mode supports Enter=keep and `none`=clear.
- **Dependencies/files:** `/etc/passwd`; `finger(1)` as consumer of these fields.
- **Integration role:** User self-service metadata editing in account records, used by legacy user-info tooling.
- **Risks/quirks:** Translation note warns option compatibility differs across `chfn` implementations (notably SuSE/JFH variant: `-w`/`-r` instead of documented fields; `-o` semantics unclear, often root-only).
- **Study notes:** This page reflects historical behavior and distro variance; treat option set as implementation-specific.

### `sources/base-system/shadow/man/hu/man1/chsh.1`
- **Purpose:** Hungarian man page for `chsh`, changing a user’s login shell.
- **Important symbols/configuration:** `-s <shell>` or interactive prompt when omitted.
- **Dependencies/files:** `/etc/passwd` (shell field), `/etc/shells` (allowed shells list).
- **Integration role:** Account-policy boundary for shell changes, with stronger privileges for root.
- **Risks/quirks:** Non-root users are restricted to listed shells; restricted-shell users may be unable to switch back; warning against listing problematic shells (example discusses `/bin/rsh`).
- **Study notes:** Good reference for shell-allowlist policy semantics and privilege split (self vs admin).

### `sources/base-system/shadow/man/hu/man1/gpasswd.1`
- **Purpose:** Hungarian man page for `gpasswd`, administering group membership/admin/password data.
- **Important symbols/configuration:** `-a` add user, `-d` remove user, `-A` set group admins, `-M` set members, `-r` remove group password, `-R` restrict `newgrp` access.
- **Dependencies/files:** `/etc/group`; `/etc/gshadow` when shadow group support is compiled in (`SHADOWGPR` mentioned in text).
- **Integration role:** Operational interface for delegated group administration (root and group admins).
- **Risks/quirks:** Group passwords are a shared secret model; `-R`/`-r` materially alter `newgrp(1)` behavior; compile-time feature gating affects whether `/etc/gshadow` is used.
- **Study notes:** Key linkage is with `newgrp(1)` authentication path and group-level authorization workflows.

### `sources/base-system/shadow/man/hu/man1/login.1`
- **Purpose:** Hungarian man page for `login`, interactive system sign-in flow.
- **Important symbols/configuration:** Username/password authentication, password-expiry handling, environment initialization, optional `.hushlogin`.
- **Dependencies/files:** `/etc/passwd`, `/etc/shadow`, `/etc/motd`, `/etc/nologin`, `/etc/ttytype`, `/var/run/utmp`, `/var/log/wtmp`, `$HOME/.hushlogin`.
- **Integration role:** Entry point that binds authentication, session accounting, environment setup, and user messaging.
- **Risks/quirks:** Behavior depends on compile-time options and system configuration; path/layout may vary by system; execution context matters (login shell constraints).
- **Study notes:** Useful map of post-auth session setup responsibilities and legacy account/session files.

### `sources/base-system/shadow/man/hu/man1/newgrp.1`
- **Purpose:** Hungarian man page for `newgrp`/`sg`, changing effective group context.
- **Important symbols/configuration:** `newgrp [-] [group]`; `sg [-] [group [-c command]]`; `-` reinitializes environment like login.
- **Dependencies/files:** `/etc/passwd`, `/etc/group`; command execution via `/bin/sh` for `sg -c`.
- **Integration role:** Temporary/interactive group-context switching for permissions and cooperative workflows.
- **Risks/quirks:** Access rules depend on membership and group password state; with no group password and non-member, access is denied; compile-time variability noted.
- **Study notes:** Distinction is process model: `newgrp` replaces shell context, `sg` runs command/subshell and returns.

### `sources/base-system/shadow/man/hu/man1/passwd.1`
- **Purpose:** Hungarian man page for `passwd`, covering user and group password management plus aging/locking controls.
- **Important symbols/configuration:** Includes user password change flow and admin controls such as `-l/-u/-d/-S`, aging knobs `-x/-n/-w/-i`, group mode `-g` with `-r/-R`.
- **Dependencies/files:** `/etc/passwd`, `/etc/shadow`; references `group(5)`, `passwd(5)`, `shadow(5)`.
- **Integration role:** Central credential lifecycle interface (set/change/expire/lock/status) bridging user self-service and admin policy.
- **Risks/quirks:** Complexity checks and available options can differ by system/build; warns of NIS-related limitations; group passwords are explicitly called a security concern.
- **Study notes:** This page combines policy guidance (password quality) with operational flags; treat it as both UX and security-policy documentation.

### `sources/base-system/shadow/man/hu/man1/sg.1`
- **Purpose:** Stub man page that redirects to `newgrp(1)` using `.so man1/newgrp.1`.
- **Important symbols/configuration:** No standalone option docs here; canonical documentation is in `newgrp.1`.
- **Dependencies/files:** Man-page include mechanism (`.so`) and target file `man1/newgrp.1`.
- **Integration role:** Alias documentation path for `sg` to avoid duplicated maintenance.
- **Risks/quirks:** If include resolution fails, `sg` docs appear missing; content drift is avoided by design.
- **Study notes:** Treat `sg` and `newgrp` docs as a single source in this tree.

### `sources/base-system/shadow/man/hu/man1/su.1`
- **Purpose:** Hungarian man page for GNU `su` (Shell Utilities era), executing a shell/command as another user.
- **Important symbols/configuration:** `-`, `-l/--login`, `-m/-p/--preserve-environment`, `-s/--shell`, `-c/--command`, `-f/--fast`, plus `--help/--version`.
- **Dependencies/files:** `/etc/passwd`, `/etc/shells`; optional `syslog(3)` integration for attempt logging.
- **Integration role:** Privilege/context transition tool between ordinary and elevated accounts, with environment-control semantics.
- **Risks/quirks:** Restricted-shell checks and environment handling are security-sensitive; behavior is GNU-specific and historical; wheel-group support is intentionally absent (documented rationale).
- **Study notes:** Important for understanding policy tradeoffs: authentication rules, env sanitization modes, and implementation stance on admin gating.

