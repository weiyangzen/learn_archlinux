# Research: sources/base-system/shadow/man/ko/man5/passwd.5

Source group: `group-004493-13e2644a071b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/man/ko/man5/passwd.5`

**Purpose**
- Korean man-page source (`man 5 passwd`) documenting the `/etc/passwd` file format and operational/security implications.
- Explains historical plaintext-readable password-hash practice vs shadow-password model (`/etc/shadow`).

**Important Symbols / Configuration**
- Canonical record format:
  - `계정:패스워드:UID:GID:GECOS:디렉토리:쉘`
- Field semantics documented:
  - `계정` (login name, lowercase recommended),
  - `패스워드` (encrypted password or `*`),
  - `UID`, `GID`,
  - `GECOS` (informational/full name),
  - `directory` (`$HOME`),
  - `shell` (login shell; empty implies `/bin/sh`).
- Behavioral notes:
  - New accounts should start with `*` in password field; set real password via `passwd(1)`.
  - Invalid/nonexistent shell blocks `login(1)` login path.
  - Group consistency warning: `GID` should match `/etc/group` entry (or group must not yet exist).

**Dependencies / Cross-References**
- References runtime/system interfaces: `/etc/passwd`, `/etc/shadow`, `/etc/group`.
- Linked man pages: `passwd(1)`, `login(1)`, `su(1)`, `group(5)`, `shadow(5)`, plus remote/scheduled execution paths (`rlogin(1)`, `rsh(1)`, `cron(1)`, `at(1)`).

**Integration Role**
- Part of Shadow package localized documentation tree (`man/ko`), providing Korean-language operator guidance.
- Serves as policy/behavior documentation that complements account-management binaries and NSS/auth stack expectations.

**Risks / Caveats**
- Translation appears old (dated around 1998; Korean translation note 2000), so some security guidance may be historically accurate but operationally outdated (e.g., `rlogin/rsh` context).
- Potential typo/format issue in source: standalone `PP` line likely intended as `.PP`, which may affect roff rendering.
- Locking-account warning is important: changing password/shell fields may not disable all access vectors (`cron`, existing processes, possibly `su`).

**Study Notes**
- This file is documentation source, not executable policy; enforcement happens in tools/PAM/login services.
- For modern hardening interpretation, correlate with current `shadow(5)` and PAM/account-locking docs before operational use.

