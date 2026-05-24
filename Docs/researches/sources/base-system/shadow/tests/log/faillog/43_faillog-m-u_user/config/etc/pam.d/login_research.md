# Research: sources/base-system/shadow/tests/log/faillog/43_faillog-m-u_user/config/etc/pam.d/login

Source group: `group-006462-2190e97301d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/43_faillog-m-u_user/config/etc/pam.d/login`

**Purpose**  
PAM stack definition for the `login` service used in a Shadow test fixture. It models a realistic distro-style `/etc/pam.d/login` while explicitly enabling faillog-related accounting via `pam_tally.so per_user`.

**Important symbols / configuration**  
- `auth optional pam_faildelay.so delay=3000000`: sets 3s auth failure delay.
- `auth [...] pam_securetty.so`: root TTY restriction policy using explicit control map.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key test-relevant line; enables per-user tally tracking.
- `session ... pam_selinux.so close/open`: SELinux context cleanup/open around session lifecycle.
- `session required pam_env.so ...`: imports environment and locale files.
- `@include common-auth/common-account/common-session/common-password`: pulls shared PAM policy layers.
- Optional session UX/accounting modules: `pam_lastlog`, `pam_motd`, `pam_mail`, plus `pam_limits`.

**Dependencies**  
Relies on PAM module availability and config files: `pam_*` shared objects, `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, and included `common-*` PAM snippets.

**Integration role**  
Acts as the login-time authentication/account/session policy in this test config tree. For the `faillog` test case, `pam_tally.so per_user` is the integration pivot connecting login attempts to failure accounting behavior being validated.

**Risks / edge cases**  
- `pam_tally.so` is legacy on some systems (often replaced by `pam_tally2`/`pam_faillock`), so portability of this fixture may vary.
- Behavior is strongly affected by included `common-*` files; test outcomes can drift if those differ.
- `pam_securetty` control-map choices affect username probing vs root-password exposure tradeoffs.
- SELinux module presence/absence changes session-path outcomes (handled via tolerant control flags here).

**Study notes**  
- For this work item, focus tracing on `pam_tally.so per_user` and how login failures are recorded/reset in the associated Shadow test flow.
- Distinguish module *control flags* (`required`, `requisite`, custom map) from module options (`per_user`, `delay=...`) since both impact observed auth behavior.

