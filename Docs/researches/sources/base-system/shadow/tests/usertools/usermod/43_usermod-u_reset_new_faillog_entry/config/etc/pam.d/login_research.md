# Research: sources/base-system/shadow/tests/usertools/usermod/43_usermod-u_reset_new_faillog_entry/config/etc/pam.d/login

Source group: `group-008186-45031a57b0de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/43_usermod-u_reset_new_faillog_entry/config/etc/pam.d/login`

**Purpose**
- PAM stack for the `login` service used by this Shadow test fixture.
- Configures authentication/session behavior with explicit faillog-related accounting (`pam_tally.so per_user`), which is likely central to validating `usermod -u` behavior around resetting/migrating failure records.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: 3s failure delay.
- `auth [...] pam_securetty.so`: restricts root on insecure TTYs with custom control flags.
- `auth requisite pam_nologin.so`: blocks non-root if `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: per-user failed-auth counter hook (key for faillog/tally semantics).
- `@include common-auth`, `common-account`, `common-session`, `common-password`: imports baseline distro PAM policy.
- `session ... pam_selinux.so close/open`: SELinux context teardown/setup around session lifecycle.
- `session required pam_env.so ...`: environment loading from `/etc/environment` and `/etc/default/locale`.
- Optional session UX/accounting modules: `pam_lastlog.so`, `pam_motd.so`, `pam_mail.so`, plus `pam_limits.so`.

**Dependencies**
- PAM runtime and modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- Included policy files: `/etc/pam.d/common-*`.
- Referenced system files: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*`.

**Integration role in this test area**
- Provides a deterministic login policy under test-local `config/etc/pam.d/login`.
- Ensures failed-login accounting is active so user identity changes (`usermod -u`) can be observed against tally/faillog state.
- Includes standard account/session chain, so behavior is closer to real system login flow than a minimal mock.

**Risks / gotchas**
- `pam_tally.so` is legacy on many modern systems (often replaced by `pam_tally2`/`pam_faillock`); portability may vary.
- Heavy reliance on `@include common-*` means test behavior can shift with host/base-image PAM defaults.
- Security/control-flag ordering is sensitive; changing module order can alter whether counters are updated before denial.
- SELinux module presence/absence changes execution path (`module_unknown=ignore`), possibly masking policy differences.

**Study notes**
- Confirm where tally/faillog files are stored in this test environment and how assertions read them.
- Check companion test scripts for expectations around UID remap vs counter reset/migration.
- Verify whether the test harness pins `common-*` content; if not, consider fixture-local copies for reproducibility.

