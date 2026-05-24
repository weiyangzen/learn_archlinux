# Research: sources/base-system/shadow/tests/log/faillog/34_faillog-l-u_range/config/etc/pam.d/login

Source group: `group-006427-47bf8c8c4d0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/shadow/tests/log/faillog/34_faillog-l-u_range/config/etc/pam.d/login](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/faillog/34_faillog-l-u_range/config/etc/pam.d/login)

**Purpose**
- PAM stack for Shadow `login` service used as test fixture in a `faillog`-focused scenario.
- Models a realistic distro-style `login` policy while explicitly enabling failure accounting via PAM.

**Important Symbols / Configuration**
- `auth optional pam_faildelay.so delay=3000000`: introduces auth failure delay (3s).
- `auth ... pam_securetty.so`: root-on-secure-TTY gate with explicit control map.
- `auth requisite pam_nologin.so`: blocks non-root when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key faillog-related line; per-user failed-login tracking.
- `@include common-auth/common-account/common-session/common-password`: imports shared PAM policy blocks.
- `session ... pam_selinux.so close/open`: SELinux context handling at session start/end.
- Session extras: `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, optional `pam_group`.

**Dependencies**
- PAM modules: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`, `pam_group`.
- External config/files referenced by behavior: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*`, and included `common-*` PAM files.

**Integration Role**
- Serves as a controlled auth/session policy input for the `faillog` test case (`34_faillog-l-u_range`), ensuring failed-login accounting is active and interacts with a full login stack rather than an isolated module.

**Risks / Fragility**
- Uses `pam_tally.so`, which is legacy on many modern systems (`pam_tally2`/`pam_faillock` often replace it); portability risk for host-based execution.
- Behavior depends heavily on included `common-*` files; fixture outcomes may drift if those are not pinned in the test environment.
- SELinux module control flags can alter pass/fail paths depending on module availability/state.
- Security semantics around `pam_securetty` control-map comments indicate tradeoff between root typo handling and user-enumeration exposure.

**Study Notes**
- For this test family, the pivotal assertion surface is `pam_tally.so per_user` plus ordering in `auth` phase.
- If researching failures, compare expected `faillog -u` range output against auth attempts while checking whether shared includes introduce account/session side effects.
- Distinguish fixture intent (faillog coverage) from distro hardening defaults embedded in the same file.

