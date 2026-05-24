# Research: sources/base-system/shadow/tests/log/faillog/44_faillog-m-u_range/config/etc/pam.d/login

Source group: `group-006466-a4f1f2f63ee5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/44_faillog-m-u_range/config/etc/pam.d/login`

**Purpose**
- PAM stack template for the `login` service used in Shadow test fixture `faillog-m-u_range`.
- Models realistic distro-style `/etc/pam.d/login` behavior while explicitly enabling failure tracking (`pam_tally.so per_user`) for faillog-related test coverage.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: imposes 3s failure delay.
- `auth [...] pam_securetty.so`: root login restricted to secure TTYs with custom control flags.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key faillog/tally hook added for this test scenario.
- `session ... pam_selinux.so close/open`: SELinux context handling at session start/end.
- `session required pam_env.so ...`: environment loading from `/etc/environment` and `/etc/default/locale`.
- `@include common-auth/common-account/common-session/common-password`: delegates core auth/account/session/password policy to shared stacks.
- Optional UX/session modules: `pam_lastlog`, `pam_motd`, `pam_mail`, plus `pam_limits`.

**Dependencies**
- PAM modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- Files referenced at runtime: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, plus included `common-*` PAM config files.
- SELinux availability influences behavior via `module_unknown=ignore` controls.

**Integration role**
- Serves as test-controlled login policy input under `tests/log/faillog/.../config`.
- Ensures faillog test logic is exercised through PAM auth flow rather than only shadow tools internals.
- Included `common-*` means test outcomes may depend on baseline shared PAM configs in the test environment.

**Risks / edge cases**
- `pam_tally.so` availability/semantics can vary across PAM versions; missing module could alter or break expected faillog behavior.
- Because `common-*` is included, non-hermetic test environments may introduce policy drift.
- SELinux lines are tolerant (`ignore`/`module_unknown=ignore`), which improves portability but may hide SELinux-specific regressions.
- `pam_securetty` control flags affect root prompt/rejection flow and can change expected auth interaction patterns.

**Study notes**
- For this fixture, prioritize tracing auth order: `pam_securetty` → `pam_nologin` → `pam_tally` → `common-auth`.
- Validate how `per_user` tally data maps to the specific `44_faillog-m-u_range` assertions.
- Cross-check whether test harness supplies deterministic `common-*` configs; if not, isolate them when reproducing failures.

