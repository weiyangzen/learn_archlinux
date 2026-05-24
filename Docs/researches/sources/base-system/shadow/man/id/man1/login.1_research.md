# Research: sources/base-system/shadow/man/id/man1/login.1

Source group: `group-004483-a6ef77473094`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/man/id/man1/chsh.1`

- **Purpose**: Indonesian man page for `chsh(1)` (“change login shell”), documenting interactive and flag-based shell changes.
- **Important symbols/configuration**:
  - Options: `-s/--shell`, `-l/--list-shells`, `-u/--help`, `-v/--version`.
  - Files referenced: `/etc/shells` (valid shell list), plus cross-refs to `login(1)`, `passwd(5)`, `shells(5)`.
  - Behavior note: accepts full executable path; warns if not present in `/etc/shells`.
- **Dependencies**:
  - Runtime policy/data from `/etc/shells`.
  - Account shell field in `/etc/passwd` is implied target state, though not explicitly detailed here.
- **Integration role**:
  - User-facing documentation layer for account-management tooling in the base system (`shadow` docs set, Indonesian locale).
  - Helps administrators/users understand shell change constraints and discover valid shells.
- **Risks**:
  - Very old upstream metadata (1994/2005 era) may not reflect current implementation details/options.
  - Translation quality/terminology drift may cause ambiguity for current users.
  - Security/usability risk if operators assume any executable is acceptable despite policy controls around `/etc/shells`.
- **Study notes**:
  - Compare against the current English `chsh(1)` in the same tree to detect option drift.
  - Verify whether `-u` is still the canonical help short flag in shipped binary.
  - Treat this as localized documentation, not authoritative source for current behavior.

## `sources/base-system/shadow/man/id/man1/login.1`

- **Purpose**: Indonesian man page for `login(1)` describing local/remote login flow, environment setup, access controls, and related files.
- **Important symbols/configuration**:
  - Options: `-p` (preserve env), `-h hostname` (remote host, privileged), `-f name` (skip second auth; caveated).
  - Access-control files: `/etc/nologin`, `/etc/securetty`, `/etc/usertty`.
  - Session/accounting files: `/var/run/utmp`, `/var/log/wtmp`, `/var/log/lastlog`.
  - User experience/config: `.hushlogin`, `/etc/motd`, `/usr/spool/mail/*`.
  - `usertty` grammar concepts: `CLASSES`, `GROUPS`, `USERS`, `origin` patterns (TTY, domain suffix, IPv4/mask, optional time spec).
- **Dependencies**:
  - PAM-era systems may differ, but this doc reflects classic login stack assumptions (`getty`, `telnetd`, tty policy files).
  - Strong coupling to `/etc/passwd`, `/etc/group`, tty devices, and syslog logging behavior.
- **Integration role**:
  - Security-critical operational documentation for authentication entrypoint behavior.
  - Bridges account DB, terminal policy, host-origin restrictions, and login-time environment initialization.
- **Risks**:
  - Mixed-language and typo artifacts suggest aging translation; possible misunderstanding of exact semantics.
  - Mentions legacy mechanisms (`/etc/usertty`, telnet/rlogin contexts) that may be deprecated or disabled in modern deployments.
  - Misinterpreting `-f`/`-h` behavior can create security assumptions that no longer hold under PAM or distro patches.
- **Study notes**:
  - Validate against current distro `login(1)` and PAM configuration docs before operational use.
  - Check whether `/etc/usertty` is actually enabled/parsed in the build; many modern stacks ignore it.
  - Treat the file as historical/localized reference; verify security behavior from code and active auth stack configuration.

