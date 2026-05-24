# Research: sources/base-system/shadow/tests/log/faillog/35_faillog-l-u_open_range/config/etc/pam.d/login

Source group: `group-006431-1102b238c09f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/35_faillog-l-u_open_range/config/etc/pam.d/login`

**Purpose**
This is a PAM service stack for `login` used in the Shadow test fixture, with explicit `pam_tally.so per_user` added for faillog-related behavior. It models authentication, account/session setup, and login-time security controls that affect how failed login attempts are counted and surfaced.

**Important Symbols / Configuration**
- `auth optional pam_faildelay.so delay=3000000`: adds 3s failure delay.
- `auth [...] pam_securetty.so`: restricts root login to secure TTYs with custom control flags.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key faillog/tally hook; tracks failures per user.
- `@include common-auth`, `common-account`, `common-session`, `common-password`: imports distro baseline PAM policies.
- `session ... pam_selinux.so close/open`: SELinux context handling at session boundaries.
- `session required pam_env.so ...`: reads `/etc/environment` and `/etc/default/locale`.
- Optional session UX/accounting modules: `pam_lastlog`, `pam_motd`, `pam_mail`, plus `pam_limits`.

**Dependencies**
- PAM runtime and modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, and included `common-*` PAM files.
- SELinux presence changes behavior of `pam_selinux.so` paths.

**Integration Role**
In this test path, the file is part of a synthetic `/etc/pam.d/login` used to exercise faillog/open-range logic under a realistic login stack. `pam_tally.so per_user` is the critical integration point connecting authentication failures to faillog/tally state that test cases likely inspect.

**Risks / Sensitivities**
- Module order is security-critical; moving `pam_selinux` or `pam_nologin` changes semantics.
- `pam_tally.so` is legacy on some modern systems (often replaced by `pam_tally2`/`pam_faillock`), so portability across PAM versions may be fragile.
- `@include common-*` makes behavior partially external; test reproducibility depends on fixture completeness.
- `pam_securetty` control flags affect user-enumeration vs root-password exposure tradeoffs.

**Study Notes**
- For this work item, focus on how `pam_tally.so per_user` interacts with login failures and user selection ranges (`faillog -l/-u` test intent).
- Verify whether the test harness supplies deterministic `common-*` includes; otherwise results may vary by environment.
- Compare expected faillog output against scenarios gated by `pam_nologin` and `pam_securetty`, since early auth rejection can change whether tallies increment.

