# Research: sources/base-system/shadow/tests/log/faillog/37_faillog-l-a-u_user/config/etc/pam.d/login

Source group: `group-006439-22de607c2170`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/37_faillog-l-a-u_user/config/etc/pam.d/login`

**Purpose**
- PAM stack for the `login` service used by this Shadow test fixture.
- Specifically includes faillog-related behavior (`pam_tally.so per_user`) while modeling a fairly complete real-world `/etc/pam.d/login`.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: 3s failure delay.
- `auth ... pam_securetty.so`: blocks root on insecure TTYs with explicit control flags.
- `auth requisite pam_nologin.so`: blocks non-root when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key test-relevant line for per-user failure counting.
- `@include common-auth|common-account|common-session|common-password`: delegates core auth/account/session/password policy to shared PAM includes.
- SELinux session guards:
  - `pam_selinux.so close` first in session stack.
  - `pam_selinux.so open` near session end.
- Environment/session extras: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, optional `pam_group`.

**Dependencies**
- PAM modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files referenced by modules:
  - `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`,
  - `/etc/security/group.conf`, `/etc/security/limits.conf`,
  - shared PAM include files (`common-*`).

**Integration role**
- Acts as login-policy input for the test case under `tests/log/faillog/...`.
- Ensures authentication attempts flow through both standard login controls and faillog/tally accounting, enabling test coverage of lock/failure logging behavior under realistic PAM ordering.

**Risks / edge cases**
- `pam_tally.so` is legacy on many modern systems (often replaced by newer tally/faillock modules), so portability of the fixture can vary by distro/module availability.
- Behavior is highly order-sensitive: moving `pam_nologin`, `pam_securetty`, or `pam_tally` changes observable auth outcomes.
- `@include common-*` introduces external variability; test determinism depends on fixture-provided include content.
- SELinux lines use tolerant control mappings for `module_unknown`; security context behavior differs when SELinux module is absent vs present.

**Study notes**
- For faillog-focused analysis, trace `auth` phase in order, especially interactions among `pam_securetty` → `pam_nologin` → `pam_tally` → `common-auth`.
- To understand expected test results, inspect companion fixture files for `common-*` and any tally/faillog state files manipulated by this test.

