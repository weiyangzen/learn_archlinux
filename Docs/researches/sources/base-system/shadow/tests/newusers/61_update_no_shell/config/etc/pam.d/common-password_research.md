# Research: sources/base-system/shadow/tests/newusers/61_update_no_shell/config/etc/pam.d/common-password

Source group: `group-006829-36823a51f717`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/61_update_no_shell/config/etc/pam.d/common-password`

- **Purpose**
  - Test fixture PAM stack for password changes, shared via `@include` by service-specific PAM files in this scenario.
  - Models a Debian/Ubuntu-style `common-password` layout managed by `pam-auth-update`.

- **Important symbols / configuration**
  - `password [success=1 default=ignore] pam_unix.so obscure`
    - Primary password module; `obscure` enables stricter password checks.
    - Control syntax means a success skips the next rule.
  - `password requisite pam_deny.so`
    - Hard fail path if prior modules did not succeed.
  - `password required pam_permit.so`
    - Ensures a positive return is present to avoid “no success code set” style failures after control-flow jumps.
  - Comments note historical options (`md5`, `OBSCURE_CHECKS_ENAB`) but active config only uses `obscure`.

- **Dependencies**
  - PAM framework and modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
  - Included indirectly by service files (here, `newusers` file).

- **Integration role**
  - Serves as reusable password policy/decision stack for this test case.
  - In this fixture, it defines how Shadow’s `newusers`/`chpasswd` PAM service processes password updates.

- **Risks / edge behavior**
  - Control-flow semantics are subtle: `[success=1 default=ignore]` + deny/permit ordering can be misread.
  - `pam_permit.so` is intentionally permissive; safety relies on earlier modules/rules and control flags.
  - Fixture may diverge from host distro defaults if copied without understanding PAM stack behavior.

- **Study notes**
  - Read this as a PAM control-flow test scaffold, not just policy text.
  - To reason outcomes, trace return codes across all three rules in order.

---

## FILE: `sources/base-system/shadow/tests/newusers/61_update_no_shell/config/etc/pam.d/newusers`

- **Purpose**
  - Minimal PAM service config for Shadow `chpasswd`/`newusers` test path.

- **Important symbols / configuration**
  - `@include common-password`
    - Delegates all password handling behavior to the shared `common-password` file.

- **Dependencies**
  - Depends entirely on presence and correctness of sibling `common-password` config.
  - Requires PAM include support and the mapped service name used by the test harness.

- **Integration role**
  - Connects the `newusers` service entrypoint to the shared password module stack in this test directory.
  - Keeps service config minimal so behavior is centralized in one fixture file.

- **Risks / edge behavior**
  - Any change in included file immediately changes this service behavior.
  - Missing/incorrect include path would break PAM resolution for the service.

- **Study notes**
  - Treat this file as wiring only; substantive behavior lives in `common-password`.
  - When debugging test outcomes, inspect include target first.

