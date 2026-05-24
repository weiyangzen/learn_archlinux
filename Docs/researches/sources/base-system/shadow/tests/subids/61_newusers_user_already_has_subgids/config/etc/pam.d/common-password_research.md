# Research: sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/config/etc/pam.d/common-password

Source group: `group-007220-06e908168b45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/config/etc/pam.d/common-password`

**Purpose**
- Test fixture for Debian-style PAM password stack used by `newusers`/`chpasswd` service path in this shadow test case.
- Defines shared password-changing policy via `common-password`, intended to be included by service-specific PAM files.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module.
  - Control flag skips next rule on success (`success=1`), otherwise ignores by default.
  - `obscure` enables stricter password-quality checks in `pam_unix`.
- `password requisite pam_deny.so`
  - Hard fail fallback if no previous module succeeded.
- `password required pam_permit.so`
  - Forces a positive stack result path so “no-success-code” edge cases do not surface as generic failure.
- Comments indicate this block is `pam-auth-update` managed and split into “Primary” and “Additional” module blocks.

**Dependencies**
- PAM runtime (`libpam`) and modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Debian/Ubuntu-style include/layout conventions (`common-password`, `@include` usage in service files).

**Integration role**
- Acts as reusable password policy backend for `newusers` PAM service file in this test scenario.
- In this test tree, it provides deterministic auth-stack behavior while testing subid/subgid-related `newusers` behavior.

**Risks**
- Environment sensitivity: assumes module availability and Debian PAM include conventions.
- Behavior coupling to control flags (`success=1`, `default=ignore`) can be subtle; small edits can invert pass/fail semantics.
- `obscure` policy may introduce distro/version-dependent validation differences in tests.

**Study notes**
- Validate execution flow of PAM control flags with this exact stack order.
- Cross-check whether test intent depends on password policy success vs only account provisioning side effects.
- Compare with upstream/default `common-password` templates to detect fixture drift.

---

### FILE: `sources/base-system/shadow/tests/subids/61_newusers_user_already_has_subgids/config/etc/pam.d/newusers`

**Purpose**
- Service-specific PAM config for Shadow `chpasswd`/`newusers` path in this test fixture.

**Important symbols / configuration**
- Single directive: `@include common-password`
  - Delegates all password stack behavior to the shared file above.

**Dependencies**
- Requires resolver support for `@include` and presence of `common-password` in the same PAM config root.
- Indirectly depends on all modules declared in `common-password`.

**Integration role**
- Minimal adapter layer: ties `newusers` service name to shared password policy used during test execution.
- Keeps service file intentionally thin so policy changes are centralized in one fixture file.

**Risks**
- Any breakage or semantic change in `common-password` immediately affects `newusers` behavior.
- Non-Debian PAM parsers or alternate include semantics could make this fixture non-portable.

**Study notes**
- For debugging, trace `newusers` PAM calls through included stack rather than this file itself.
- If test failures occur, inspect include resolution path first, then `common-password` control-flag behavior.

