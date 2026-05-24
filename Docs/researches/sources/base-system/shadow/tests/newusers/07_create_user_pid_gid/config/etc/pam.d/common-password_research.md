# Research: sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/config/etc/pam.d/common-password

Source group: `group-006624-96b84841214c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/config/etc/pam.d/common-password`

- **Purpose**: Test fixture PAM stack for password changes, intended to be included by service-specific PAM files in this test environment.
- **Important symbols/configuration**:
  - `password [success=1 default=ignore] pam_unix.so obscure`
  - `password requisite pam_deny.so`
  - `password required pam_permit.so`
  - Uses PAM control syntax (`[success=1 default=ignore]`, `requisite`, `required`) to shape flow and final return behavior.
- **Dependencies**:
  - PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
  - Inclusion by other PAM service files (here, `newusers`).
- **Integration role**:
  - Acts as shared password-policy/auth behavior for services that `@include common-password`.
  - In this test case, it defines how `newusers`/`chpasswd` password operations are evaluated.
- **Risks / behavior sensitivities**:
  - `pam_unix.so obscure` enforces additional password checks that can affect test determinism if test passwords are weak.
  - `pam_permit.so` ensures a success code can be produced after control-flow jumps; mis-ordering these lines would materially change outcomes.
  - Comments mention `pam-auth-update` ownership; manual edits in real systems can be overwritten.
- **Study notes**:
  - This is a Debian/Ubuntu-style PAM layout with “Primary” and “Additional” block conventions.
  - The stack is minimalist: one real password backend plus deny/permit control modules.

### `sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/config/etc/pam.d/newusers`

- **Purpose**: Service PAM config fixture for Shadow’s `chpasswd` service path used by this `newusers` test.
- **Important symbols/configuration**:
  - Single directive: `@include common-password`.
- **Dependencies**:
  - Hard dependency on the local `common-password` file in the same PAM config tree.
- **Integration role**:
  - Binds `newusers` password handling to the shared stack above, so this service inherits `pam_unix` + deny/permit control behavior.
- **Risks / behavior sensitivities**:
  - Any change in `common-password` immediately changes `newusers` behavior.
  - If include resolution/path differs from expected test root setup, service auth behavior may diverge from fixture intent.
- **Study notes**:
  - Extremely thin wrapper by design; most relevant analysis for this file is in the included stack rather than local directives.

