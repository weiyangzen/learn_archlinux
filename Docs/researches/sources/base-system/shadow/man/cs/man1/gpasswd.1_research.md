# Research: sources/base-system/shadow/man/cs/man1/gpasswd.1

Source group: `group-004466-6752aed68561`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/man/cs/man1/gpasswd.1`
- **Purpose**: Czech man page for `gpasswd(1)`; describes administration of group membership/admins/passwords in `/etc/group` (and `/etc/gshadow` if built with `SHADOWGRP` support).
- **Important symbols/configuration**:
  - Command forms: `gpasswd group`, `-a user group`, `-d user group`, `-r group`, `-R group`, `-A user,...`, `-M user,...`.
  - Files: `/etc/group`, `/etc/gshadow`.
  - Behavior link: `newgrp(1)` access depends on whether group password exists/was removed/was restricted.
- **Dependencies and related components**:
  - Directly tied to account databases (`group`, `gshadow`).
  - Operationally connected to `newgrp`, `groupadd`, `groupdel`, `groupmod`, `grpck`.
- **Integration role**:
  - Administrative interface for collaborative UNIX groups: defines who manages groups (`-A`), who belongs (`-M`/`-a`/`-d`), and whether non-members can join via password/newgrp.
- **Risks / caveats**:
  - Explicitly warns shared group passwords are a security issue.
  - `-R` vs `-r` semantics matter: one restricts `newgrp`-based access, the other removes group password.
  - Security behavior depends on build-time `SHADOWGRP` support.
- **Study notes**:
  - Track option semantics against actual binary behavior in this repo’s `shadow` version.
  - Validate auth flow with `newgrp` and whether non-member joins are still possible under each flag combination.

### `sources/base-system/shadow/man/cs/man1/su.1`
- **Purpose**: Czech man page for GNU `su(1)` behavior: run a shell under another user/group identity (default target `root`).
- **Important symbols/configuration**:
  - Options: `-c/--command`, `-f/--fast`, `-l/--login` (or `-`), `-m|-p|--preserve-environment`, `-s/--shell`, `--help`, `--version`.
  - Identity/env inputs: `/etc/passwd` shell field, optional `/etc/shells` restricted-shell checks.
  - Environment variables discussed: `HOME`, `SHELL`, `USER`, `LOGNAME`, `PATH`, `TERM`.
- **Dependencies and related components**:
  - Depends on account metadata (`/etc/passwd`, `/etc/shells`) and authentication (password unless caller UID is 0).
  - Optional syslog integration for failed (and optionally successful) `su` attempts.
- **Integration role**:
  - Core privilege/identity transition tool in base system workflows, especially interactive admin escalation and user-context command execution.
  - Defines how login-shell vs non-login-shell invocation changes environment initialization.
- **Risks / caveats**:
  - Page explicitly states it is **not actively maintained** and may be inaccurate/incomplete; Texinfo is marked authoritative.
  - `--preserve-environment` can carry caller env across identities, increasing misconfiguration/security risk.
  - `-f` meaning is shell-dependent and can be undesirable with Bourne-like shells.
- **Study notes**:
  - Treat this page as historical/reference text; verify current runtime semantics in the shipped `su` implementation.
  - Compare with PAM/policy behavior in target distro, since this page may omit modern auth/session details.

