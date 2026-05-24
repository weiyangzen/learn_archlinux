# Research: sources/base-system/shadow/tests/log/faillog/20_faillog-r-u/config/etc/pam.d/login

Source group: `group-006371-f1e9769eaea9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/20_faillog-r-u/config/etc/pam.d/login`

### Purpose
PAM service stack for Shadow `login` in a test fixture focused on `faillog`/failure tracking. It defines authentication, account/session setup, environment loading, optional login UX modules, and SELinux context handling.

### Important symbols / configuration
- `pam_faildelay.so delay=3000000` (`auth optional`): enforces 3s failure delay.
- `pam_securetty.so` with explicit control map: restricts root login to secure TTYs; behavior differs for unknown users vs root on insecure lines.
- `pam_nologin.so` (`auth requisite`): blocks non-root logins if `/etc/nologin` exists.
- `pam_tally.so per_user` (`auth required`): key test-relevant line adding per-user failure tallying.
- `@include common-auth`, `common-account`, `common-session`, `common-password`: delegates core policy to distro/common PAM stacks.
- `pam_env.so` twice (`readenv=1`, plus `/etc/default/locale`): imports environment and locale vars.
- Session modules:
  - `pam_limits.so` required (resource limits),
  - `pam_lastlog.so`, `pam_motd.so`, `pam_mail.so` optional (login info/messages),
  - `pam_selinux.so close` first and `pam_selinux.so open` near end for context transitions.

### Dependencies
- PAM modules from Linux-PAM: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, `pam_selinux`.
- External files referenced by modules/comments:
  - `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`,
  - potential `/etc/security/*` (`group.conf`, `time.conf`, `access.conf`, `limits.conf`),
  - common include files in PAM config dir (`common-*`).

### Integration role
This file is a concrete `login` PAM profile under a Shadow test path (`tests/log/faillog/.../config`), likely consumed as fixture input when validating faillog-related behavior (`pam_tally` interaction) and login policy sequencing.

### Risks / edge cases
- `pam_tally.so` is legacy on many modern systems (often replaced by `pam_tally2`/`pam_faillock`); portability risk in contemporary environments.
- Security/usability tradeoff in `pam_securetty` control flags can affect user enumeration vs root password prompting behavior.
- Ordering is sensitive:
  - SELinux `close` must remain first session rule;
  - SELinux `open` must remain after user-context-relevant setup.
- Reliance on `@include common-*` means behavior is highly environment-dependent; fixture reproducibility can vary if included stacks differ.

### Study notes
- Compare this fixture with sibling `faillog` test configs to see what specifically changes around `pam_tally` and expected log outputs.
- Trace how `auth required pam_tally.so per_user` affects failure counters versus `pam_nologin`/`pam_securetty` early exits.
- If validating on modern distros, map expected behavior differences due to module deprecations and replacement stacks.

