# Research: sources/base-system/shadow/tests/newusers/60_update_no_gecos/config/etc/pam.d/common-password

Source group: `group-006825-1a222796d749`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/60_update_no_gecos/config/etc/pam.d/common-password`

**Purpose**
- Defines the shared PAM password-change stack used by services that include `common-password`.
- In this fixture, it provides a minimal, deterministic password policy path for test behavior.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module.
  - `success=1` skips the next rule on success.
  - `default=ignore` avoids immediate hard failure on non-success return paths.
  - `obscure` enables stricter password quality checks in `pam_unix`.
- `password requisite pam_deny.so`
  - Hard fail fallback if prior modules did not succeed.
- `password required pam_permit.so`
  - Forces a positive stack state when appropriate to avoid “no success code set” failure cases in jump-based control flow.

**Dependencies**
- PAM runtime and module loader.
- `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Upstream include consumers (e.g., service-specific PAM files).

**Integration role**
- Acts as shared policy layer included by `newusers` PAM service config.
- In this test tree, likely controls whether password updates via shadow tooling succeed without extra site-specific modules.

**Risks / edge cases**
- `obscure` may reject weak/generated test passwords, causing unexpected test failures if fixtures don’t match policy.
- Control-flag semantics (`success=1`) are order-sensitive; reordering modules changes behavior.
- Comments note `pam-auth-update` management; manual edits may drift from distro-generated defaults in real systems.

**Study notes**
- Verify expected return-code flow through the stack for success/failure branches.
- Compare against distro baseline `common-password` to understand what the fixture intentionally omits (e.g., cracklib/pwquality modules).

---

### FILE: `sources/base-system/shadow/tests/newusers/60_update_no_gecos/config/etc/pam.d/newusers`

**Purpose**
- PAM service definition for Shadow `chpasswd`/`newusers` password update path in this test scenario.

**Important symbols / configuration**
- `@include common-password`
  - Delegates all password module logic to shared stack.

**Dependencies**
- Included file: `etc/pam.d/common-password` in this fixture.
- PAM include processing support.

**Integration role**
- Thin service wrapper binding `newusers` operations to the shared password rules.
- Keeps service config minimal while letting tests vary behavior via `common-password` fixture content.

**Risks / edge cases**
- If include resolution differs across environments, behavior can diverge.
- No service-specific overrides; any needed exception for `newusers` must be implemented in shared stack, impacting all includers.

**Study notes**
- Trace how the test harness stages this file into an isolated PAM root (if applicable), since host PAM files must not leak into test results.
- Confirm whether target command in this test invokes `newusers` directly or via `chpasswd` service naming conventions.

