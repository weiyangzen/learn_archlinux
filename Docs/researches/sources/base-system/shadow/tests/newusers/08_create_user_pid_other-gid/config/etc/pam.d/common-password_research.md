# Research: sources/base-system/shadow/tests/newusers/08_create_user_pid_other-gid/config/etc/pam.d/common-password

Source group: `group-006628-c17ac7ff73fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/08_create_user_pid_other-gid/config/etc/pam.d/common-password`

- **Purpose**: Defines the shared PAM password-change stack used by services that include `common-password`.
- **Important symbols/configuration**:
  - `password [success=1 default=ignore] pam_unix.so obscure`
    - Primary password module; `obscure` enables stricter password quality checks in `pam_unix`.
    - Control flag jumps over next rule on success (`success=1`).
  - `password requisite pam_deny.so`
    - Hard-fail fallback if no prior module succeeds.
  - `password required pam_permit.so`
    - Ensures a positive return path if stack logic would otherwise produce no success code.
- **Dependencies**:
  - PAM framework and shared objects: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
  - Upstream stack-management expectation via `pam-auth-update`.
- **Integration role**:
  - Acts as reusable policy included by service-specific PAM files (including this test’s `newusers` PAM file).
  - In this test setup, it defines exactly how password updates are validated/accepted for `newusers` operations.
- **Risks / behavior edges**:
  - `pam_permit.so` can be risky in misordered or overly permissive stacks; safety here relies on earlier module outcomes and control flags.
  - `obscure` policy may reject weak/generated passwords and affect test determinism if inputs are not compliant.
- **Study notes**:
  - To reason about outcomes, trace PAM control flow (`success=1`, `requisite`, `required`) rather than only module list order.
  - Compare with distro defaults when investigating cross-environment test differences.

## FILE: `sources/base-system/shadow/tests/newusers/08_create_user_pid_other-gid/config/etc/pam.d/newusers`

- **Purpose**: Service-specific PAM config for Shadow’s `chpasswd`/`newusers` password handling in this test fixture.
- **Important symbols/configuration**:
  - `@include common-password` delegates the entire password policy to the shared stack.
- **Dependencies**:
  - Directly depends on `etc/pam.d/common-password` in the same fixture tree.
  - Indirectly depends on all modules referenced there.
- **Integration role**:
  - Minimal wrapper that binds `newusers` service behavior to the shared password policy, keeping fixture policy centralized.
- **Risks / behavior edges**:
  - Any change in `common-password` immediately changes `newusers` behavior; debugging must include included file resolution.
  - If include resolution differs by PAM implementation/environment, behavior may diverge.
- **Study notes**:
  - Treat this file as an entrypoint; real logic is in included stack.
  - For test analysis, inspect include chain first before attributing failures to `newusers` itself.

