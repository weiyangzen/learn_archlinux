# Research: sources/base-system/shadow/tests/newusers/06_create_user_gid/config/etc/pam.d/common-password

Source group: `group-006620-6d286433264c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/06_create_user_gid/config/etc/pam.d/common-password`

- **Purpose:** Defines the shared PAM password stack used by services that include `common-password` in this test fixture.
- **Important symbols/configuration:**
  - `password [success=1 default=ignore] pam_unix.so obscure`
  - `password requisite pam_deny.so`
  - `password required pam_permit.so`
  - Control-flow pattern: success in `pam_unix` skips the deny line, then hits `pam_permit`; non-success falls through to `pam_deny`.
- **Dependencies:** Linux-PAM framework and loadable modules `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- **Integration role:** Acts as the central password policy stack for service-specific PAM files (including this work item’s `pam.d/newusers` include).
- **Risks/edge concerns:**
  - `obscure` can reject weak passwords; tests may fail if fixtures use simple passwords.
  - Behavior depends on distro PAM semantics and available modules; missing module files can hard-fail password operations.
  - Comments indicate `pam-auth-update` management style, which is Debian/Ubuntu-oriented and may not match all environments.
- **Study notes:** Useful to trace PAM control flags (`success=1`, `requisite`, `required`) to understand why the stack is fail-closed unless `pam_unix` succeeds.

## FILE: `sources/base-system/shadow/tests/newusers/06_create_user_gid/config/etc/pam.d/newusers`

- **Purpose:** Service-specific PAM entry for `newusers` test context; delegates password handling to shared config.
- **Important symbols/configuration:**
  - `@include common-password` (the only active rule).
  - Header comment mentions Shadow `chpasswd` service, while filename is `newusers`; this is likely intentional reuse or a copied comment.
- **Dependencies:** Requires resolver support for `@include` and presence of `common-password` in the same PAM config tree.
- **Integration role:** Connects `newusers` operations in this fixture to the shared password policy defined above, avoiding duplicated stack rules.
- **Risks/edge concerns:**
  - If include resolution fails (path/layout differences), password stage for `newusers` will break.
  - Any change in `common-password` immediately affects this service, which is good for consistency but increases coupling.
- **Study notes:** This file is intentionally thin; substantive behavior is entirely inherited from `common-password`.

