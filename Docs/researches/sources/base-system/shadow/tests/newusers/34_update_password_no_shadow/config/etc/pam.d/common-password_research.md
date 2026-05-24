# Research: sources/base-system/shadow/tests/newusers/34_update_password_no_shadow/config/etc/pam.d/common-password

Source group: `group-006723-fc8a51403683`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/34_update_password_no_shadow/config/etc/pam.d/common-password`

- **Purpose**
  - Defines the shared PAM password-change stack used by services that include `common-password`.
  - In this test fixture, it controls how password updates are validated and accepted/denied.

- **Important symbols/configuration**
  - `password [success=1 default=ignore] pam_unix.so obscure`
    - Primary password module (`pam_unix`) with `obscure` policy checks.
    - Control flag means successful result skips the next rule.
  - `password requisite pam_deny.so`
    - Hard fail fallback if prior modules did not produce success.
  - `password required pam_permit.so`
    - Ensures a positive stack state when earlier rules only “jump”/ignore.
  - Comments indicate Debian/Ubuntu-style `pam-auth-update` managed block.

- **Dependencies**
  - PAM framework (`libpam`) and modules:
    - `pam_unix.so`
    - `pam_deny.so`
    - `pam_permit.so`

- **Integration role**
  - Acts as the reusable password policy/auth stack for `newusers`/`chpasswd` PAM service config in this test case.

- **Risks / behavior sensitivities**
  - `obscure` can reject weak/test passwords; test data quality matters.
  - Control-flow (`success=1`) is order-sensitive; reordering changes outcomes.
  - This file is distro-style and PAM-version sensitive; semantics may vary outside expected environment.

- **Study notes**
  - Focus on PAM control syntax (`[success=1 default=ignore]`) and module ordering effects.
  - Compare with shadow tests that alter `common-password` to isolate password-update path differences.

## `sources/base-system/shadow/tests/newusers/34_update_password_no_shadow/config/etc/pam.d/newusers`

- **Purpose**
  - Service-specific PAM config for Shadow `chpasswd` service used by `newusers`-related flows in this fixture.

- **Important symbols/configuration**
  - `@include common-password`
    - Delegates all password handling to the shared `common-password` stack.

- **Dependencies**
  - Depends directly on `/etc/pam.d/common-password` content and PAM include processing.

- **Integration role**
  - Thin adapter: binds `chpasswd`/`newusers` service name to the shared password policy chain defined above.

- **Risks / behavior sensitivities**
  - Any change in `common-password` immediately changes `newusers` behavior.
  - Include syntax and resolution are PAM implementation/distribution dependent.

- **Study notes**
  - Treat this as an indirection point; root-cause behavior in `common-password`, not here.
  - Useful for testing service wiring separately from module policy logic.

