# Research: sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/config/etc/pam.d/common-password

Source group: `group-006684-3ca7692c6f11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/config/etc/pam.d/common-password`

**Purpose**
- Defines the shared PAM password-change stack used by service-specific PAM files in this test fixture.
- Provides a realistic distro-style baseline (`pam-auth-update`-managed layout) for password operations during `newusers`/`chpasswd` flows.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password handler.
  - Control flag means: on success, skip next rule; otherwise ignore and continue.
  - `obscure` enables extra password quality checks in `pam_unix`.
- `password requisite pam_deny.so`
  - Hard fail fallback if no prior module succeeds.
- `password required pam_permit.so`
  - Ensures stack can return a positive status path when appropriate after control jumps.

**Dependencies**
- PAM runtime and modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Semantic dependency on Linux-PAM control-flag behavior.

**Integration role**
- Acts as the included shared policy for service files (here, `pam.d/newusers`).
- In this test case, it controls how password updates are validated/accepted when Shadow tools invoke PAM.

**Risks**
- `obscure` can reject weak/generated passwords and make tests sensitive to password input quality.
- Behavior can vary with PAM module availability/build/runtime environment.
- Control-flow flags (`success=1`) are easy to misread; small edits can invert outcomes.

**Study notes**
- Read this as a PAM decision chain, not a simple linear allow/deny list.
- For debugging test failures, verify which module returned first success/failure and how jump semantics applied.

---

## FILE: `sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/config/etc/pam.d/newusers`

**Purpose**
- Service-specific PAM config for Shadow’s `chpasswd` service path in this fixture.

**Important symbols / configuration**
- `@include common-password`
  - Delegates all password policy/logic to the shared file above.

**Dependencies**
- Directly depends on `common-password` existing in the fixture path.
- Indirectly depends on its PAM modules (`pam_unix`, `pam_deny`, `pam_permit`).

**Integration role**
- Binds Shadow `newusers`/`chpasswd` execution to the shared password policy without duplicating rules.
- Keeps test setup modular and consistent with Debian-style PAM include patterns.

**Risks**
- Any change in `common-password` immediately affects this service.
- Missing or misresolved include path would break PAM auth stack for this service.

**Study notes**
- Treat this file as a routing layer; substantive behavior lives in included configs.
- When tracing failures, start at this include edge, then inspect `common-password` rule outcomes.

