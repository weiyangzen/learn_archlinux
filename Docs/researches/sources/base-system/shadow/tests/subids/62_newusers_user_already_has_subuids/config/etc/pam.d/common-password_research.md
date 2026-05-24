# Research: sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/config/etc/pam.d/common-password

Source group: `group-007224-0f47e8ab7ebb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/config/etc/pam.d/common-password`

- **Purpose**: Defines the shared PAM password stack used by services in this test fixture. It is the common include target for password-change operations.
- **Important symbols/configuration**:
  - `password [success=1 default=ignore] pam_unix.so obscure`: primary password backend; `obscure` enables basic strength/complexity checks in `pam_unix`.
  - `password requisite pam_deny.so`: hard fail fallback if no prior module succeeded.
  - `password required pam_permit.so`: ensures a positive return path exists when stack control jumps would otherwise leave no success state.
  - Comments indicate intended management model via `pam-auth-update` and primary/additional block structure.
- **Dependencies**:
  - PAM framework and modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
  - Service files that `@include` this file.
- **Integration role**:
  - Acts as reusable password policy/flow wiring for test-local PAM service configs (including `newusers` in this work item), helping make test behavior reproducible.
- **Risks**:
  - Minimal module set: no extra quality/history modules beyond `pam_unix obscure`; behavior may differ from hardened real systems.
  - Control-flag flow is subtle; incorrect edits can accidentally deny all changes or mask failure paths.
- **Study notes**:
  - Focus on PAM control syntax (`[success=1 default=ignore]`, `requisite`, `required`) to understand why `pam_permit` is needed here.
  - Confirm whether the test depends on permissive/minimal password policy versus full distro defaults.

### `sources/base-system/shadow/tests/subids/62_newusers_user_already_has_subuids/config/etc/pam.d/newusers`

- **Purpose**: PAM service definition for Shadow’s `chpasswd`/`newusers` path in this fixture.
- **Important symbols/configuration**:
  - `@include common-password`: delegates all password logic to the shared stack; no service-specific overrides.
- **Dependencies**:
  - Direct dependency on sibling `common-password` file.
  - Indirect dependency on modules referenced there (`pam_unix`, `pam_deny`, `pam_permit`).
- **Integration role**:
  - Binds the `newusers` service to the shared password rules used in this test scenario (`user already has subuids`), keeping configuration centralized.
- **Risks**:
  - Any change in `common-password` immediately impacts `newusers`; coupling is intentional but broad.
  - If include resolution fails in test environment, `newusers` password operations will fail early.
- **Study notes**:
  - Treat this file as a thin routing layer; most behavior analysis belongs to `common-password`.
  - Verify service name mapping in Shadow/PAM test harness to ensure this file is the one actually loaded.

