# Research: sources/base-system/shadow/tests/log/faillog/57_faillog-r_empty_file/config/etc/pam.d/login

Source group: `group-006514-09485cf82df3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/57_faillog-r_empty_file/config/etc/pam.d/login`

**Purpose**
- PAM stack fixture for Shadow `login` service inside a `faillog` test scenario (`57_faillog-r_empty_file`).
- Models a realistic distro-style `/etc/pam.d/login` with explicit faillog-related accounting via `pam_tally.so per_user`.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: adds 3s auth failure delay.
- `auth [...] pam_securetty.so`: restricts root login to secure TTYs with nuanced control flags.
- `auth requisite pam_nologin.so`: blocks non-root logins when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key test-relevant line; per-user failure tallying enabled.
- `@include common-auth|common-account|common-session|common-password`: pulls in shared PAM policy layers.
- SELinux session guards:
  - `pam_selinux.so close` first in session stack.
  - `pam_selinux.so open` near session end.
- Session environment and UX modules: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.

**Dependencies**
- Runtime PAM modules must be available: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- Referenced config/files: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, and included `common-*` PAM files.

**Integration role in this test area**
- Provides the login-service auth/session policy context under which Shadow/faillog behavior is exercised.
- `pam_tally.so per_user` is the likely hook ensuring failed-login accounting state exists even when faillog data starts empty.

**Risks / edge cases**
- `pam_tally.so` is legacy on many modern systems (often replaced by `pam_tally2`/`pam_faillock`), so portability of this fixture may be limited.
- Behavior depends on included `common-*` files not shown here; test outcomes can vary if those fixtures differ.
- SELinux lines are tolerant (`module_unknown=ignore`) but still introduce conditional behavior based on module presence.

**Study notes**
- For this test family, focus first on auth-order effects: `pam_securetty` → `pam_nologin` → `pam_tally` → `common-auth`.
- Track which module writes/reads failure counters versus what Shadow’s `faillog` command reads in the specific test harness.
- If debugging mismatches, inspect fixture versions of `common-auth` and any generated faillog/tally files alongside this PAM stack.

