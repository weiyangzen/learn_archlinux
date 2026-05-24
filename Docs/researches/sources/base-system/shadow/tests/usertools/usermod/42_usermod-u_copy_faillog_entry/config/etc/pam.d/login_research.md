# Research: sources/base-system/shadow/tests/usertools/usermod/42_usermod-u_copy_faillog_entry/config/etc/pam.d/login

Source group: `group-008181-cf260cdac2df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/42_usermod-u_copy_faillog_entry/config/etc/pam.d/login`

**Purpose**
- PAM stack fixture for the `login` service used by a Shadow test scenario (`usermod -u` faillog-copy case).
- Ensures login attempts produce/update per-user failure accounting (`pam_tally.so per_user`), which is likely necessary for validating faillog-related behavior after UID changes.

**Important Symbols / Configuration**
- `auth optional pam_faildelay.so delay=3000000`: adds a 3s auth failure delay.
- `auth ... pam_securetty.so`: restricts root login to secure TTYs with explicit control flags.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: records auth failures per user (key for faillog-style tracking).
- `@include common-auth|common-account|common-session|common-password`: imports distro/common PAM policy.
- `session ... pam_selinux.so close/open`: SELinux context handling around session lifecycle.
- Session modules for environment and UX/accounting: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.

**Dependencies**
- PAM runtime and modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- External config/files referenced: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, and included `common-*` PAM files.

**Integration Role**
- Acts as a test environment config that mimics a realistic login PAM chain while explicitly enabling failure tracking.
- Connects Shadow user-management tests to authentication/accounting side effects (especially failure counters/log entries tied to user identity).

**Risks / Caveats**
- Behavior depends heavily on included `common-*` files; test outcomes may vary if those differ.
- `pam_tally.so` is legacy on some systems (often replaced by `pam_tally2`/`pam_faillock`), so portability across modern PAM stacks can be fragile.
- SELinux module presence/absence changes control flow via `module_unknown=ignore`.
- Security/usability tradeoffs in `pam_securetty` control flags are explicitly noted in comments.

**Study Notes**
- For this test family, focus on how failed-login records are keyed (user/UID) and how `usermod -u` is expected to preserve/migrate those records.
- Cross-check companion test files for assertions on faillog/tally state before/after UID change.
- Confirm whether the test harness pins PAM module versions, since module naming/semantics can affect reproducibility.

