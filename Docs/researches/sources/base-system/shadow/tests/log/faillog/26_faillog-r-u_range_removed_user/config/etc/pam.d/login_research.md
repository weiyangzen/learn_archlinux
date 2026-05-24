# Research: sources/base-system/shadow/tests/log/faillog/26_faillog-r-u_range_removed_user/config/etc/pam.d/login

Source group: `group-006395-bfd8af256659`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/26_faillog-r-u_range_removed_user/config/etc/pam.d/login`

**Purpose**
- PAM stack fixture for the Shadow `login` service used in a `faillog`-focused test scenario.
- Captures a realistic login policy where failed-auth tracking is explicitly enabled (`pam_tally.so per_user`) so test behavior can exercise faillog-related paths.

**Important symbols / configuration**
- `auth optional pam_faildelay.so delay=3000000`: fixed auth failure delay.
- `auth ... pam_securetty.so`: root TTY restriction logic with explicit control flags.
- `auth requisite pam_nologin.so`: blocks non-root login when `/etc/nologin` exists.
- `auth required pam_tally.so per_user`: key faillog-related hook in this fixture.
- `@include common-auth`, `common-account`, `common-session`, `common-password`: imports distro-standard PAM stacks.
- `session ... pam_selinux.so close/open`: SELinux context transition boundaries.
- Session modules for environment, limits, lastlog, motd, and mail (`pam_env`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`).

**Dependencies**
- PAM module set: `pam_faildelay`, `pam_securetty`, `pam_nologin`, `pam_tally`, `pam_selinux`, `pam_env`, `pam_group`, `pam_limits`, `pam_lastlog`, `pam_motd`, `pam_mail`.
- Included PAM policy fragments: `common-*`.
- External policy/data files referenced by modules: `/etc/securetty`, `/etc/nologin`, `/etc/environment`, `/etc/default/locale`, `/etc/security/*`, and SELinux availability.

**Integration role**
- Serves as test input/config under `tests/log/faillog/...`, not generic runtime docs.
- Ensures login auth flow in the test includes per-user failure counting, which is central to validating user-range/remove-user behavior around faillog tooling.

**Risks / sharp edges**
- PAM ordering is critical; moving modules can change auth semantics or logging side effects.
- `pam_securetty` control behavior affects whether invalid usernames are prompted, with explicit enumeration/security tradeoff noted in comments.
- SELinux `close`/`open` placement is safety-sensitive for context correctness.
- Uses `pam_tally`, which may be legacy on some systems; portability across PAM variants can be fragile.

**Study notes**
- For this test family, focus first on how `pam_tally.so per_user` interacts with account lifecycle operations (`faillog -r/-u` behavior implied by directory name).
- Compare this fixture with neighboring test configs to isolate exactly which PAM lines are required for faillog state creation and cleanup behavior.

