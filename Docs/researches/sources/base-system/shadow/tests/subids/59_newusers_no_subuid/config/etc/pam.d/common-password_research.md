# Research: sources/base-system/shadow/tests/subids/59_newusers_no_subuid/config/etc/pam.d/common-password

Source group: `group-007212-a7bafb89e324`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/59_newusers_no_subuid/config/etc/pam.d/common-password`

**Purpose**
- Defines the shared PAM `password` stack used by services that include `common-password` in this test fixture.

**Important symbols/configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password-changing module.
  - `obscure` enables stricter password-quality checks in `pam_unix`.
  - `success=1` means a success skips the next rule.
- `password requisite pam_deny.so`
  - Hard fail fallback if prior module chain does not succeed.
- `password required pam_permit.so`
  - Ensures a positive return path exists when control-flow jumps occur.

**Dependencies**
- PAM framework behavior for extended control syntax (`[success=1 default=ignore]`).
- Modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.

**Integration role**
- Acts as the reusable password policy block for service-specific PAM files in this test config (notably `newusers` below).

**Risks / edge cases**
- Control-flow is nontrivial; changing rule order can invert allow/deny behavior.
- `obscure` behavior depends on PAM/libpam versions and local policy defaults.
- `pam_permit.so` is safe here only because it follows a deny fallback pattern; misuse elsewhere can weaken auth policy.

**Study notes**
- This is a classic Debian/Ubuntu-style `pam-auth-update` managed layout.
- Good file to trace PAM jump semantics in tests that validate user/password provisioning flows.

---

### FILE: `sources/base-system/shadow/tests/subids/59_newusers_no_subuid/config/etc/pam.d/newusers`

**Purpose**
- Service-specific PAM config for Shadow tooling in this fixture; delegates password handling to shared policy.

**Important symbols/configuration**
- `@include common-password`
  - Pulls in the full password stack from `common-password` rather than defining local rules.

**Dependencies**
- Requires `common-password` file presence and valid parsing by PAM include mechanism.
- Tied to Shadow test harness path (`.../shadow/tests/subids/...`).

**Integration role**
- Minimal adapter layer so `newusers` service uses the common password stack during this test scenario.

**Risks / edge cases**
- Any change in `common-password` directly affects `newusers` behavior.
- Comment says “`chpasswd` service” in a `newusers` file; likely intentional reuse/template text, but potentially confusing during debugging.

**Study notes**
- This file is intentionally thin; most behavior is centralized in included config, so troubleshooting should start there.

