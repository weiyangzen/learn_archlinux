# Research: sources/base-system/shadow/tests/newusers/10_create_user_gid-as-group-bar/config/etc/pam.d/common-password

Source group: `group-006636-b7b376ce7055`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/10_create_user_gid-as-group-bar/config/etc/pam.d/common-password`

- **Purpose**: Test-fixture PAM stack for password change operations, intended to be included by service-specific PAM files in this scenario.
- **Important symbols/config**:
  - `password [success=1 default=ignore] pam_unix.so obscure`
    - Primary password module; `obscure` enables stricter password quality checks in `pam_unix`.
    - Control flag skips one following rule on success (`success=1`).
  - `password requisite pam_deny.so`
    - Immediate hard-fail fallback if prior modules do not produce success.
  - `password required pam_permit.so`
    - Forces a positive stack result path when control flow jumps around and no module set success.
- **Dependencies**:
  - PAM runtime and modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
  - Service files that `@include common-password`.
- **Integration role**:
  - Acts as the reusable password policy block consumed by `pam.d/newusers` in this test case.
  - Mirrors Debian/Ubuntu-style `pam-auth-update` managed layout, so behavior resembles real systems.
- **Risks / edge behavior**:
  - `obscure` may reject weak/generated passwords, which can cause test failures if test inputs are not policy-compliant.
  - Control-flow semantics (`success=1`, `requisite`, `required`) are subtle; small ordering changes can alter pass/fail outcomes.
- **Study notes**:
  - Read with PAM control flag semantics in mind; this file is mostly about stack flow correctness rather than custom modules.
  - Useful reference when debugging why password updates fail during `newusers`/`chpasswd`-related tests.

## FILE: `sources/base-system/shadow/tests/newusers/10_create_user_gid-as-group-bar/config/etc/pam.d/newusers`

- **Purpose**: Service PAM entry for Shadow password update path used in this test fixture.
- **Important symbols/config**:
  - `@include common-password`
    - Delegates all password handling logic to the shared stack above.
- **Dependencies**:
  - Directly depends on `config/etc/pam.d/common-password`.
  - Indirectly depends on modules loaded there (`pam_unix`, `pam_deny`, `pam_permit`).
- **Integration role**:
  - Binds the `newusers` test service to the shared password policy, keeping service file minimal and centralized.
- **Risks / edge behavior**:
  - Any misconfiguration in `common-password` fully propagates here.
  - No service-specific overrides, so debugging must focus on the included file and PAM module availability.
- **Study notes**:
  - This file is intentionally thin; the real behavior is entirely in the included common stack.
  - In this test tree, check include resolution paths carefully when reproducing failures in isolated environments.

