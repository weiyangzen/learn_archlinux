# Research: sources/base-system/shadow/tests/log/faillog/17_faillog-t/config/etc/pam.d/login

Source group: `group-006360-632286cbea8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/17_faillog-t/config/etc/pam.d/login`

### Purpose
PAM stack for the Shadow `login` service used in this test fixture. It defines authentication, account/session controls, and logging behavior, including explicit support for failed-login tracking (`pam_tally.so per_user`) relevant to faillog-focused testing.

### Important symbols / configuration
- `auth optional pam_faildelay.so delay=3000000`: imposes 3s auth failure delay.
- `auth [...] pam_securetty.so`: protects root login on insecure TTYs with custom control map.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: enables per-user failure counting (core faillog-related line).
- `@include common-auth`, `common-account`, `common-session`, `common-password`: delegates baseline policy to shared PAM snippets.
- `session ... pam_selinux.so close/open`: SELinux context handling at session boundaries.
- `session required pam_env.so ...`: imports environment from `/etc/environment` and `/etc/default/locale`.
- Optional session UX/accounting modules: `pam_lastlog`, `pam_motd`, `pam_mail`, plus `pam_limits`.

### Dependencies
- PAM modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, PAM include files (`common-*`), and optional `/etc/security/*` configs referenced in comments.

### Integration role
Acts as the `login` service policy input in the shadow test tree (`tests/log/faillog/...`). It integrates failure accounting (`pam_tally`) with the normal distro-style login PAM flow, so faillog/tally behavior can be validated under realistic auth/session ordering.

### Risks / gotchas
- Module ordering is security-critical (notably SELinux close first, open last; tally before/with auth flow expectations).
- `pam_tally.so` is legacy on some modern systems (often replaced by `pam_tally2`/`pam_faillock`); portability issues may affect test realism across distros.
- Behavior depends on included `common-*` files not shown here; test outcomes can drift if those differ.
- Optional modules (`pam_mail`, `pam_motd`, etc.) can add side effects/noise in log-based assertions.

### Study notes
- This file is heavily annotated as a mapping from historical `login.defs` knobs to PAM modules, useful for understanding migration from monolithic login settings to PAM policy.
- For faillog research, focus first on `pam_tally.so per_user` and its interaction point with `common-auth` and root/tty gating (`pam_securetty`).

