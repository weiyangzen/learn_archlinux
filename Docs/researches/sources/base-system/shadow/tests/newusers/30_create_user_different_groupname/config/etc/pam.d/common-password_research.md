# Research: sources/base-system/shadow/tests/newusers/30_create_user_different_groupname/config/etc/pam.d/common-password

Source group: `group-006709-e64293e3025c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/30_create_user_different_groupname/config/etc/pam.d/common-password`

**Purpose**
- Defines the shared PAM password-change stack used by services that include `common-password`.
- In this test fixture, it provides the effective password policy/flow for `newusers` via indirection.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module.
  - Control syntax means success skips the next rule; otherwise ignore and continue.
  - `obscure` enables additional password quality checks in `pam_unix`.
- `password requisite pam_deny.so`
  - Hard fail fallback when no prior module succeeds.
- `password required pam_permit.so`
  - Ensures a positive stack result exists to avoid “no success code set” failure edge cases.
- Comments note this layout matches `pam-auth-update` managed “Primary/Additional” block structure.

**Dependencies**
- PAM framework parser/control-flag semantics.
- `pam_unix.so`, `pam_deny.so`, `pam_permit.so` modules.
- Included by service-specific PAM files (here: `newusers`).

**Integration role**
- Acts as the reusable password backend for service files under `etc/pam.d/*`.
- For this test scenario, it determines whether password setting for created users passes/fails and under what conditions.

**Risks / edge cases**
- `obscure` can reject weak/generated passwords unexpectedly in automated tests.
- Control-flow (`success=1`) is subtle; editing order/flags can invert behavior.
- If `pam_unix.so` is unavailable/misconfigured, flow falls into deny path.

**Study notes**
- Validate expected PAM return-code flow step-by-step when debugging test failures.
- Compare with distro defaults if fixture behavior diverges from host environment.

---

## FILE: `sources/base-system/shadow/tests/newusers/30_create_user_different_groupname/config/etc/pam.d/newusers`

**Purpose**
- Service-specific PAM config for Shadow `chpasswd`/`newusers` password handling in this fixture.

**Important symbols / configuration**
- `@include common-password`
  - Delegates all password logic to `common-password`; no local overrides.

**Dependencies**
- Requires resolvable `common-password` include file in PAM config root.
- Indirectly depends on modules referenced there (`pam_unix`, `pam_deny`, `pam_permit`).

**Integration role**
- Thin integration point wiring Shadow tooling to the shared password policy stack.
- Keeps service config minimal and centralizes behavior in one common file.

**Risks / edge cases**
- Any change in `common-password` immediately impacts `newusers` behavior.
- Include resolution/path issues will break authentication stack loading.

**Study notes**
- Debug `newusers` password outcomes by inspecting `common-password` first; this file is only a pointer.

