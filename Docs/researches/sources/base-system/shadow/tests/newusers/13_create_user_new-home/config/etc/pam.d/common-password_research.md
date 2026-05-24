# Research: sources/base-system/shadow/tests/newusers/13_create_user_new-home/config/etc/pam.d/common-password

Source group: `group-006648-222db629d7f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/13_create_user_new-home/config/etc/pam.d/common-password`

**Purpose**
- Defines the shared PAM password-change stack used by services that include `common-password`.
- In this test fixture, it provides deterministic password policy behavior for Shadow/newusers-related testing.

**Important symbols/configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
- `password requisite pam_deny.so`
- `password required pam_permit.so`
- Control-flow meaning:
- `[success=1 default=ignore]` makes success in `pam_unix.so` skip the next rule.
- `pam_deny.so` hard-fails when reached (`requisite`).
- `pam_permit.so` guarantees a positive terminal status if no earlier module set one.

**Dependencies**
- PAM core stack evaluation semantics.
- `pam_unix.so`, `pam_deny.so`, `pam_permit.so` modules.
- Upstream inclusion by service-specific PAM files (e.g., `newusers` here).

**Integration role**
- Acts as the canonical password module chain consumed via `@include common-password`.
- Ensures password updates flow through `pam_unix` with `obscure` checks in this test environment.

**Risks**
- `pam_permit.so` can mask misconfiguration if stack ordering/control flags are altered.
- Behavior is sensitive to PAM control syntax; small edits can invert pass/fail flow.
- `obscure` policy may cause test fragility if expectations assume weaker password acceptance.

**Study notes**
- Key thing to verify in tests is PAM jump behavior around `[success=1 ...]`.
- This file appears intentionally minimal and close to Debian/Ubuntu-style `pam-auth-update` managed structure.

---

## FILE: `sources/base-system/shadow/tests/newusers/13_create_user_new-home/config/etc/pam.d/newusers`

**Purpose**
- Service-specific PAM entry for Shadow’s `chpasswd`/`newusers` password handling path in this fixture.

**Important symbols/configuration**
- `@include common-password` is the only active directive.

**Dependencies**
- Directly depends on `common-password` being present and valid.
- Indirectly depends on modules referenced there (`pam_unix`, `pam_deny`, `pam_permit`).

**Integration role**
- Thin adapter: delegates all password policy and result logic to the shared password stack.
- Keeps service file simple while centralizing policy in one common file for test consistency.

**Risks**
- Any change in `common-password` immediately affects `newusers` behavior.
- If include resolution fails in the test harness, password operations fail or behave unexpectedly.

**Study notes**
- For debugging newusers test outcomes, inspect `common-password` first; this file mainly wires inclusion.
- Minimal config suggests the test focuses on account/home creation behavior, not service-specific PAM customization.

