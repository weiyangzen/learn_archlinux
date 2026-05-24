# Research: sources/base-system/shadow/tests/newusers/49_multiple_system_users/config/etc/pam.d/common-password

Source group: `group-006790-2bb103fb685a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/49_multiple_system_users/config/etc/pam.d/common-password`

**Purpose**
- Defines the shared PAM `password` stack used by services that include `common-password`.
- In this test fixture, it controls how password-change operations behave for `newusers`/`chpasswd` flows under Shadow tests.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module.
  - `success=1` skips the next rule on success.
  - `obscure` enables stricter password quality checks in `pam_unix`.
- `password requisite pam_deny.so`
  - Hard-fail fallback if no prior module produced success.
- `password required pam_permit.so`
  - Ensures stack can return a positive code path when jump logic bypasses explicit success setters.
- Comments indicate Debian/Ubuntu-style `pam-auth-update` managed layout with “Primary” and “Additional” blocks.

**Dependencies**
- PAM framework and control-flag semantics.
- Runtime PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Included indirectly by service-specific PAM files (here: `newusers`).

**Integration role**
- Acts as reusable policy for password updates across included services.
- In this fixture, it is the effective policy body used by `etc/pam.d/newusers`.

**Risks / edge cases**
- `obscure` can reject weak/generated passwords, potentially causing test fragility if fixture inputs are low-entropy.
- Behavior depends on PAM module availability in test environment; missing modules causes non-representative failures.
- Control-flow (`success=1`) is subtle; changing rule order can invert outcomes.

**Study notes**
- To reason about test outcomes, trace PAM rule execution with control flags, not just module list.
- Compare against distro defaults: this fixture mirrors common Debian-ish stack behavior, useful for portability checks.

---

### FILE: `sources/base-system/shadow/tests/newusers/49_multiple_system_users/config/etc/pam.d/newusers`

**Purpose**
- Service-specific PAM config for Shadow `chpasswd`/`newusers` path in this test case.

**Important symbols / configuration**
- `@include common-password`
  - Delegates all password policy logic to the shared `common-password` file.
  - No local overrides in this fixture.

**Dependencies**
- PAM include mechanism.
- Presence and correctness of sibling `common-password` file.

**Integration role**
- Thin binding layer: ties the `newusers` service name to the shared password stack.
- Ensures test exercises include-based PAM composition instead of inline service rules.

**Risks / edge cases**
- Any change in `common-password` directly affects `newusers` behavior.
- If include resolution differs by environment/PAM version, test behavior can diverge.

**Study notes**
- For debugging, inspect included file first; this file is intentionally minimal.
- Good fixture pattern for isolating service identity from shared authentication policy logic.

