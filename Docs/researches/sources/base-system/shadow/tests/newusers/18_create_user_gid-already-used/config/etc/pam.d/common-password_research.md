# Research: sources/base-system/shadow/tests/newusers/18_create_user_gid-already-used/config/etc/pam.d/common-password

Source group: `group-006668-bf610a3978fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/18_create_user_gid-already-used/config/etc/pam.d/common-password`

**Purpose**
- Defines the shared PAM password-change stack used by services that include `common-password`.
- In this test fixture, it provides deterministic password-module behavior for Shadow-related tooling.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password handler via `pam_unix.so`.
  - Control flags mean successful auth skips the next rule; otherwise ignore and continue.
  - `obscure` enables stricter password-quality checks in `pam_unix`.
- `password requisite pam_deny.so`
  - Hard fail fallback if no prior module succeeds.
- `password required pam_permit.so`
  - Ensures a positive stack result path when control-flow jumps could otherwise leave no success code.

**Dependencies**
- PAM runtime and modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Inclusion by service-specific PAM files (here, `newusers`).

**Integration role**
- Acts as the shared password policy/mechanism layer.
- Any service using `@include common-password` inherits this stack, so test behavior for password updates is centralized here.

**Risks**
- `obscure` policy can cause failures unrelated to the specific test target (GID collision), potentially adding noise.
- PAM control-flow (`success=1`, deny/permit ordering) is subtle; small edits can invert pass/fail outcomes.

**Study notes**
- To reason about failures, trace PAM control flags first, then module return codes.
- In this fixture, verify whether password policy failures are expected or incidental to the GID-focused scenario.

---

### FILE: `sources/base-system/shadow/tests/newusers/18_create_user_gid-already-used/config/etc/pam.d/newusers`

**Purpose**
- Service-specific PAM config for Shadow’s `chpasswd` service path in this test setup.
- Minimal wrapper that delegates password handling to shared policy.

**Important symbols / configuration**
- `@include common-password`
  - Imports the stack from `etc/pam.d/common-password` with no local overrides.

**Dependencies**
- Direct dependency on the local `common-password` file.
- Indirectly depends on all modules referenced there (`pam_unix`, `pam_deny`, `pam_permit`).

**Integration role**
- Binds `newusers`/`chpasswd` password processing to the common stack, ensuring consistency with other services in the fixture.

**Risks**
- No service-local guardrails: any change in `common-password` immediately changes `newusers` behavior.
- Debugging may be misleading if one expects `newusers`-specific policy; actual logic lives in included file.

**Study notes**
- For this test case, inspect `common-password` first when triaging `newusers` password-related outcomes.
- Keep in mind the test target is GID reuse; PAM here is supporting context, not necessarily the primary assertion target.

