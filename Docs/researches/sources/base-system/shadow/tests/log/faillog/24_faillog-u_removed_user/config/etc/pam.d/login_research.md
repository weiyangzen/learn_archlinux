# Research: sources/base-system/shadow/tests/log/faillog/24_faillog-u_removed_user/config/etc/pam.d/login

Source group: `group-006387-0ed91be1d3cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/24_faillog-u_removed_user/config/etc/pam.d/login`

Path: [config/etc/pam.d/login](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/faillog/24_faillog-u_removed_user/config/etc/pam.d/login)

- **Purpose**
  - PAM stack for the Shadow `login` service used in this test fixture.
  - Encodes classic login policy (secure TTY for root, nologin gate, env/session setup) plus explicit faillog-related counting via `pam_tally.so per_user`.

- **Important symbols / configuration**
  - `auth optional pam_faildelay.so delay=3000000`: 3s auth failure delay.
  - `auth [...] pam_securetty.so`: root-on-secure-tty enforcement with custom control map (`user_unknown=bad`, `default=die`) affecting username probing behavior.
  - `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
  - `auth required pam_tally.so per_user`: key test hook; tracks failures per user.
  - `session ... pam_selinux.so close/open`: SELinux context close first, open last.
  - `@include common-auth/common-account/common-session/common-password`: delegates core auth/account/session/password logic to distro common PAM includes.
  - Optional informational session modules: `pam_lastlog`, `pam_motd`, `pam_mail`.
  - `pam_env` and `pam_limits` configure environment and resource limits.

- **Dependencies**
  - PAM runtime and modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
  - External config/files: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, and included PAM policy files (`common-*`).

- **Integration role in this test area**
  - This fixture likely validates faillog behavior when users are removed (`24_faillog-u_removed_user`), with `pam_tally.so per_user` ensuring failed-login records are user-scoped and therefore relevant to user deletion/cleanup semantics.

- **Risks / caveats**
  - `pam_tally.so` is legacy on many systems (often replaced by `pam_tally2`/`pam_faillock`), so portability can be brittle.
  - Control flags on `pam_securetty` intentionally trade off between root typo UX and user enumeration exposure.
  - Module ordering is security-critical (notably SELinux open/close and placement of includes); reordering can change behavior materially.
  - Missing module support in the target environment can cause silent divergence unless fail modes are strict.

- **Study notes**
  - Verify how this fixture’s `pam_tally` data is asserted/cleaned in adjacent test scripts.
  - Check whether the test harness pins a PAM version/module set to avoid distro drift.
  - Compare this fixture with other Shadow test PAM configs to identify which lines are specifically required for the removed-user faillog case.

