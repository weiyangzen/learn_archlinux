# Research: sources/base-system/shadow/tests/log/faillog/50_faillog-m-a-u_range_open/config/etc/pam.d/login

Source group: `group-006490-48d5915d00c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/50_faillog-m-a-u_range_open/config/etc/pam.d/login`

**Purpose**
- PAM stack for Shadow `login` service used in this test fixture.
- Models a full login policy including auth gating, faillog-related counting, session setup, and SELinux context transitions.

**Important symbols / configuration**
- `pam_faildelay.so delay=3000000`: enforces 3s auth failure delay.
- `pam_securetty.so` with explicit control map: blocks root on insecure TTYs with nuanced handling of unknown users/default failures.
- `pam_nologin.so` (`requisite`): blocks non-root when `/etc/nologin` exists.
- `pam_tally.so per_user` (`auth required`): key addition for faillog/tally behavior in this test context.
- `@include common-auth|common-account|common-session|common-password`: defers core policy to distro/common PAM fragments.
- `pam_selinux.so close` first in `session`, `pam_selinux.so open` last: explicit SELinux context lifecycle.
- Environment/session UX modules: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, optional `pam_group`.

**Dependencies**
- PAM module shared objects: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files referenced by modules: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, plus `common-*` include files.

**Integration role**
- Acts as test input/config baseline for `shadow` faillog test case `50_faillog-m-a-u_range_open`.
- Ensures login path includes per-user tally accounting so faillog-related assertions can be exercised under realistic PAM ordering.

**Risks / sensitive points**
- Module order is security-critical; moving `pam_selinux` or `pam_nologin` can change behavior materially.
- `pam_securetty` control map has tradeoffs (root typo UX vs user enumeration vs password exposure on insecure lines), as comments note.
- Reliance on `@include common-*` means test behavior may drift with underlying distro PAM snippets.
- `pam_tally.so` is legacy in some stacks; module availability/semantics may differ across environments.

**Study notes**
- For this test, verify how `pam_tally.so per_user` updates counters relative to successful/failed auth flow.
- Cross-check whether the test harness pins or mocks `common-*` include files; otherwise outcomes may be host-dependent.
- If analyzing failures, inspect effective PAM evaluation order and control flags first, then referenced files (`securetty`, `nologin`, env files).

