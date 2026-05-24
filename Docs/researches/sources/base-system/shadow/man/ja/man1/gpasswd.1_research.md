# Research: sources/base-system/shadow/man/ja/man1/gpasswd.1

Source group: `group-004487-bc5949a8d606`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/man/ja/man1/chage.1`
- **Purpose**: Japanese man page for `chage`, documenting password aging and account-expiry controls.
- **Important symbols/config**: `-m/-M/-d/-E/-I/-W/-l`; date input as day count since 1970-01-01 or formatted date; interactive mode when no options.
- **Dependencies**: `/etc/shadow` (required), `/etc/passwd`; related to `passwd(5)` and `shadow(5)`.
- **Integration role**: Operator-facing documentation for lifecycle policy enforcement on local shadow accounts.
- **Risks**: Mis-setting `maxdays`, `expiredate`, or `inactive` can lock users out; behavior depends on shadow support being enabled.
- **Study notes**: Distinguish password expiry (`-M`) from account expiry (`-E`) and post-expiry inactivity lock (`-I`).

### FILE: `sources/base-system/shadow/man/ja/man1/chfn.1`
- **Purpose**: Japanese man page for `chfn`, editing user GECOS/profile fields.
- **Important symbols/config**: `-f/-r/-w/-h/-o`; interactive mode default; only root can change other users or unrestricted `other` field.
- **Dependencies**: `/etc/passwd`; consumer tools like `finger(1)` display these fields.
- **Integration role**: Documents identity metadata maintenance flow for users/admins.
- **Risks**: Field-content constraints (no control chars, comma, colon, equals) can break parsing if bypassed.
- **Study notes**: Clarifies privilege split between self-service edits and root-level account management.

### FILE: `sources/base-system/shadow/man/ja/man1/chsh.1`
- **Purpose**: Japanese man page for `chsh`, changing login shell.
- **Important symbols/config**: `-s login_shell`; interactive prompt if omitted; non-root shell must exist in `/etc/shells`.
- **Dependencies**: `/etc/passwd`, `/etc/shells`.
- **Integration role**: Documents shell-selection policy enforcement and account usability controls.
- **Risks**: Switching to restricted/invalid shell may prevent reverting as non-root; warns about listing restricted shells.
- **Study notes**: Root bypasses `/etc/shells` restriction; regular users do not.

### FILE: `sources/base-system/shadow/man/ja/man1/gpasswd.1`
- **Purpose**: Japanese man page for `gpasswd`, managing group admins/members/passwords.
- **Important symbols/config**: `-a/-d/-A/-M/-r/-R`; optional `/etc/gshadow` use when compiled with `SHADOWGRP`.
- **Dependencies**: `/etc/group`, `/etc/gshadow`, `newgrp(1)`.
- **Integration role**: Central docs for delegated group administration without full root intervention.
- **Risks**: Group passwords are shared secrets; `-r`/`-R` materially changes `newgrp` access semantics.
- **Study notes**: Separate concepts: membership list, group administrators, and group password policy.

### FILE: `sources/base-system/shadow/man/ja/man1/login.1`
- **Purpose**: Japanese man page for `login`, establishing authenticated sessions.
- **Important symbols/config**: `-p/-f/-h/-r`; mentions compile-time variability; environment setup (`HOME`, `SHELL`, `PATH`, etc.); `.hushlogin`.
- **Dependencies**: `/var/run/utmp`, `/var/log/wtmp`, `/etc/passwd`, `/etc/shadow`, `/etc/motd`, `/etc/nologin`, `/etc/ttytype`.
- **Integration role**: Core session-entry documentation connecting auth, account policy, environment init, and audit records.
- **Risks**: Option misuse (`-f/-h/-r`) is privileged; behavior varies by build/site config; wrong assumptions can weaken access controls.
- **Study notes**: Good cross-reference hub for login flow, password expiry prompts, and post-auth shell startup.

### FILE: `sources/base-system/shadow/man/ja/man1/newgrp.1`
- **Purpose**: Japanese man page for `newgrp`/`sg`, changing effective group context.
- **Important symbols/config**: `newgrp [-] [group]`, `sg [-] [group] [[-c] command]`; `-` reinitializes login-like environment.
- **Dependencies**: `/etc/passwd`, `/etc/group`; interaction with group passwords.
- **Integration role**: Documents temporary group-context elevation/shift in interactive and command-execution workflows.
- **Risks**: Access denial logic depends on membership + group password state; shell quoting with `sg ... -c` can cause execution mistakes.
- **Study notes**: Key semantic difference: `newgrp` may replace shell context; `sg` runs command then returns.

### FILE: `sources/base-system/shadow/man/ja/man1/passwd.1`
- **Purpose**: Japanese man page for `passwd`, covering user/group password changes plus account maintenance flags.
- **Important symbols/config**: `-f/-s` compatibility hooks (`chfn`/`chsh`), `-g/-r/-R` group modes, aging flags `-x/-n/-w/-i`, account flags `-l/-u/-d/-S/-e`.
- **Dependencies**: `/etc/passwd`, `/etc/shadow`; related `group(5)`, `shadow(5)`.
- **Integration role**: Main operator guide for credential lifecycle and lock/unlock operations.
- **Risks**: `-d` can create passwordless login; lock/unlock misuse impacts availability/security; some options depend on build/site policy and NIS context.
- **Study notes**: Security advice includes legacy DES-era framing; treat cryptography guidance as historical, not current best practice.

### FILE: `sources/base-system/shadow/man/ja/man1/sg.1`
- **Purpose**: Stub man page redirecting `sg` docs to `newgrp.1`.
- **Important symbols/config**: Single roff directive `.so man1/newgrp.1`.
- **Dependencies**: Manpage include/link mechanism.
- **Integration role**: Prevents duplicated documentation and keeps `sg` behavior synchronized with `newgrp` description.
- **Risks**: If `newgrp.1` moves or is missing, `sg` documentation breaks.
- **Study notes**: Treat `sg` as an alias entry point for the same canonical content.

### FILE: `sources/base-system/shadow/man/ja/man1/su.1`
- **Purpose**: Japanese man page for `su`, switching user identity (default root).
- **Important symbols/config**: `su [-] [username [args]]`; login-style env reset with `-`; `PATH` defaults controlled by `ENV_PATH`/`ENV_SUPATH` in `login.defs`.
- **Dependencies**: `/etc/passwd`, `/etc/shadow`, `/etc/login.defs`; related `suauth(5)`.
- **Integration role**: Documents privilege-switch workflow and environment handling during user transitions.
- **Risks**: Environment inheritance can be dangerous if misunderstood; compile-time option variability may alter expected behavior.
- **Study notes**: Distinguish plain `su` (mostly preserve env) vs `su -` (full login-like environment).

