# Research: sources/base-system/shadow/tests/newusers/20_multiple_users/config/etc/pam.d/common-password

Source group: `group-006676-62ff36036943`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/20_multiple_users/config/etc/pam.d/common-password`

**Purpose**
- Defines the shared PAM password stack used by services that include `common-password`.
- In this test fixture, it provides deterministic password-change behavior for `newusers`/`chpasswd`-style flows.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module; uses `pam_unix` with `obscure` checks.
  - Control flag jumps over next rule on success (`success=1`).
- `password requisite pam_deny.so`
  - Immediate hard fail if reached.
- `password required pam_permit.so`
  - Ensures a success code can be present when stack logic otherwise only jumps/ignores.
- Comments indicate this layout mirrors `pam-auth-update` “Primary/Additional” block structure.

**Dependencies**
- PAM framework and module shared objects: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Semantics depend on Linux-PAM control flags and stack evaluation order.

**Integration role**
- Meant to be included by service-specific PAM files (here, by `pam.d/newusers`).
- Centralizes password policy/behavior so multiple services in the test config share one stack.

**Risks / edge cases**
- `pam_unix.so obscure` can reject weak/generated passwords, potentially affecting multi-user batch test outcomes.
- Control-flow is subtle; incorrect understanding of `[success=1 default=ignore]` can misread why `pam_deny` is skipped.
- Fixture tracks distro-style defaults; behavior may differ across PAM versions/module defaults.

**Study notes**
- Verify exact return-code and jump behavior with PAM docs/manpages when diagnosing test failures.
- Treat comments about `pam-auth-update` as contextual guidance, not active logic in this fixture.

---

## FILE: `sources/base-system/shadow/tests/newusers/20_multiple_users/config/etc/pam.d/newusers`

**Purpose**
- Service-specific PAM config for Shadow’s `chpasswd` service path used by `newusers` tests.
- Minimal wrapper that delegates password handling to shared policy.

**Important symbols / configuration**
- `@include common-password`
  - Pulls in the full password stack from sibling PAM config.

**Dependencies**
- Depends directly on `etc/pam.d/common-password` existing and being parseable.
- Indirectly depends on modules referenced there (`pam_unix`, `pam_deny`, `pam_permit`).

**Integration role**
- Connects `newusers` test execution to the shared password rules without duplicating module lines.
- Ensures `newusers` behavior in this fixture is governed by the same common stack design.

**Risks / edge cases**
- If include resolution differs in test environment, service may fail to authenticate/change passwords.
- Any change in `common-password` immediately alters `newusers` behavior, so coupling is strong.

**Study notes**
- For debugging this file, inspect included stack first; this file itself is only a routing layer.
- Confirm the service name/path expected by Shadow test harness matches this PAM filename and comment intent.

