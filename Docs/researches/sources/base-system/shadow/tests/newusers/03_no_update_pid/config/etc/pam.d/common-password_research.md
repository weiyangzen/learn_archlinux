# Research: sources/base-system/shadow/tests/newusers/03_no_update_pid/config/etc/pam.d/common-password

Source group: `group-006608-9bfa9b34c546`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/newusers/03_no_update_pid/config/etc/pam.d/common-password`

**Purpose**
Defines the password-change PAM stack used by services that include `common-password` in this test fixture. It supplies deterministic module behavior for password updates during `shadow` `newusers/chpasswd`-related testing.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module; on success, control jumps over the next rule.
  - `obscure` enables extra password quality checks in `pam_unix`.
- `password requisite pam_deny.so`
  - Hard fail path if prior modules did not produce success.
- `password required pam_permit.so`
  - Ensures a positive return code path exists to avoid stack failure from missing explicit success.
- Comments indicate this is shaped like a `pam-auth-update` managed Debian-style config.

**Dependencies**
- PAM framework and control-flag semantics (`success=1`, `default=ignore`, `requisite`, `required`).
- Shared objects: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.

**Integration role**
- Acts as the shared include target for service-specific PAM files in this test config tree.
- In this work item, it is consumed by `pam.d/newusers`, so `newusers/chpasswd` password handling inherits this stack.

**Risks / edge cases**
- `pam_permit.so` can hide configuration mistakes by allowing success priming; useful in controlled tests but risky if reused in production-like configs.
- Behavior is sensitive to module availability and platform PAM defaults; missing `pam_unix` or differing PAM implementations can alter outcomes.
- `obscure` may reject weak test passwords, potentially causing test fragility if fixtures use low-complexity passwords.

**Study notes**
- Key thing to verify when tracing auth flow: `pam_unix` success skips `pam_deny`; otherwise denial triggers before permit.
- This file is likely intentionally minimal to keep test behavior predictable rather than security-hardened.

---

## `sources/base-system/shadow/tests/newusers/03_no_update_pid/config/etc/pam.d/newusers`

**Purpose**
Service-specific PAM entry for Shadow’s `chpasswd` service in this test setup.

**Important symbols / configuration**
- `@include common-password`
  - Entire password policy/flow is delegated to `common-password`.

**Dependencies**
- Depends directly on sibling include file `common-password`.
- Indirectly depends on all PAM modules referenced there.

**Integration role**
- Connects the `newusers/chpasswd` service name to the shared password stack within this fixture.
- Keeps service file thin so test behavior is centralized in one shared config.

**Risks / edge cases**
- If include resolution differs by distro/PAM parser, this file may fail or load unexpected policy.
- Any change in `common-password` immediately changes `newusers` behavior; coupling is intentional but broad.

**Study notes**
- For this test case, most meaningful logic is not here but in included `common-password`; this file is the binding point, not the policy source.

