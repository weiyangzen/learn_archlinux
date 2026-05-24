# Research: sources/base-system/shadow/tests/newusers/35_read_from_stdin/config/etc/pam.d/common-password

Source group: `group-006727-5be1affae091`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/35_read_from_stdin/config/etc/pam.d/common-password`

- **Purpose**: Defines the shared PAM password-change stack used by services that include `common-password`.
- **Important symbols/configuration**:
  - `password [success=1 default=ignore] pam_unix.so obscure`
    - Primary password module; `obscure` enables stricter password quality checks in `pam_unix`.
    - Control flag `[success=1 default=ignore]` skips the next rule on success.
  - `password requisite pam_deny.so`
    - Immediate hard-fail fallback if no earlier module succeeds.
  - `password required pam_permit.so`
    - Ensures a positive stack state to avoid “no success code set” style failures in this control-flow pattern.
  - Comments note this block is typically managed by `pam-auth-update`.
- **Dependencies**:
  - PAM framework and module loader.
  - `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
  - Included by service-specific PAM files.
- **Integration role in this test setup**:
  - Supplies password policy and pass/fail behavior for `newusers` via inclusion from service file.
  - Makes `newusers` password handling behave like system-wide password stack, not a custom test-only stack.
- **Risks / gotchas**:
  - Control-flow is order-sensitive; changing module order or flags can silently alter allow/deny behavior.
  - `obscure` can reject weak/generated test passwords, causing test fragility.
  - If local edits bypass `pam-auth-update` conventions, config drift is likely.
- **Study notes**:
  - Key learning area is PAM control syntax (`[success=1 default=ignore]`, `requisite`, `required`) and short-circuit behavior.
  - Compare with distro defaults to spot test environment assumptions.

## `sources/base-system/shadow/tests/newusers/35_read_from_stdin/config/etc/pam.d/newusers`

- **Purpose**: Service-specific PAM entry for Shadow’s `chpasswd`/`newusers` path in this test fixture.
- **Important symbols/configuration**:
  - `@include common-password`
    - Delegates all password processing rules to the shared stack.
- **Dependencies**:
  - Depends directly on `common-password` existing at expected path.
  - Indirectly depends on modules referenced there (`pam_unix`, `pam_deny`, `pam_permit`).
- **Integration role in this test setup**:
  - Minimal wrapper connecting `newusers` operations to the common password policy used in the fixture.
  - Keeps service file simple while centralizing behavior in one shared config.
- **Risks / gotchas**:
  - Any change in `common-password` immediately impacts `newusers` behavior.
  - Missing include resolution in isolated test environments would break auth stack loading.
- **Study notes**:
  - This file is intentionally thin; most behavior must be traced in included files, not here.

