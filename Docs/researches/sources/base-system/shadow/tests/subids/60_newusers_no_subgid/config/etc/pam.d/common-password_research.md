# Research: sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config/etc/pam.d/common-password

Source group: `group-007216-9a5370746761`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config/etc/pam.d/common-password`

- **Purpose:** Shared PAM password stack used by service-specific PAM files in this test fixture.
- **Important symbols/configuration:**
  - `password [success=1 default=ignore] pam_unix.so obscure`: primary password-changing module; `obscure` enables stricter password quality checks.
  - `password requisite pam_deny.so`: hard fail when prior modules do not produce acceptable success.
  - `password required pam_permit.so`: ensures a positive return path exists when control-flow jumps would otherwise leave no success code.
  - Comments indicate this layout follows `pam-auth-update` “Primary/Additional” block conventions.
- **Dependencies:**
  - Linux-PAM stack evaluation.
  - PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
  - Include consumers (for example the `newusers` PAM service file).
- **Integration role:** Acts as the policy definition that other fixture PAM service files include, so password behavior is centralized and consistent across services.
- **Risks/edge cases:**
  - Behavior is sensitive to PAM control-flag semantics (`success=1`, `requisite`, `required`); small ordering changes can alter outcomes.
  - `obscure` may reject weak/generated passwords, which can make tests brittle if test data is simplistic.
  - Missing/unavailable PAM modules in runtime environment will break authentication flow.
- **Study notes:**
  - Verify jump semantics for `[success=1 default=ignore]` in PAM docs when interpreting test outcomes.
  - Treat this as a fixture snapshot of distro-style PAM config, not necessarily universal across systems.

## FILE: `sources/base-system/shadow/tests/subids/60_newusers_no_subgid/config/etc/pam.d/newusers`

- **Purpose:** Service-specific PAM entry for Shadow `chpasswd`/`newusers` flow in this fixture.
- **Important symbols/configuration:**
  - `@include common-password`: delegates all password policy logic to shared file.
- **Dependencies:**
  - PAM include mechanism (`@include` support).
  - Presence of sibling `common-password` file.
- **Integration role:** Minimal binding layer that connects the `newusers` service name to the shared password policy, keeping policy DRY in tests.
- **Risks/edge cases:**
  - Indirection hides effective behavior unless `common-password` is read alongside it.
  - Any change in `common-password` immediately changes `newusers` behavior.
- **Study notes:**
  - For debugging failures in this service, inspect include target first; this file itself has no independent policy logic.

