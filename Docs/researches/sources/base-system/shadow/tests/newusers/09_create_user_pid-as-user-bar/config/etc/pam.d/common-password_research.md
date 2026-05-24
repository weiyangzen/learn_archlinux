# Research: sources/base-system/shadow/tests/newusers/09_create_user_pid-as-user-bar/config/etc/pam.d/common-password

Source group: `group-006632-63013b45aa14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/09_create_user_pid-as-user-bar/config/etc/pam.d/common-password`

**Purpose**
- Test fixture PAM policy for password-changing flows, intended to be included by service-specific PAM files in this scenario.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module: `pam_unix.so` with `obscure` checks enabled.
  - Control syntax (`success=1`) skips one following stack entry on success.
- `password requisite pam_deny.so`
  - Hard-fail fallback when prior module path does not yield acceptable success.
- `password required pam_permit.so`
  - Forces a non-error stack outcome when no earlier module sets success (per comment intent).
- Managed-block comments indicate Debian/Ubuntu-style `pam-auth-update` layout, with “Primary” and “Additional” blocks.

**Dependencies**
- PAM runtime and modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Consumers are service files that `@include` this config.

**Integration role**
- Provides the shared password stack used by `newusers` test PAM service config in this work item.
- Encodes expected control-flow behavior for password module success/failure in the test environment.

**Risks / caveats**
- Control-flag semantics are order-sensitive; small reordering changes behavior materially.
- `pam_permit.so` can mask misconfiguration by returning success in edge paths if used broadly.
- `obscure` policy may create environment-specific password acceptance differences across PAM versions/distros.

**Study notes**
- Verify exact PAM control-flag semantics (`success=1`, `default=ignore`, `requisite`, `required`) against `pam.conf(5)`.
- Compare with host distro defaults if test behavior diverges.

---

## FILE: `sources/base-system/shadow/tests/newusers/09_create_user_pid-as-user-bar/config/etc/pam.d/newusers`

**Purpose**
- Service-specific PAM config fixture for Shadow’s `chpasswd`/`newusers` password update path in this test case.

**Important symbols / configuration**
- `@include common-password`
  - Delegates all password policy/stack behavior to the shared `common-password` file.

**Dependencies**
- Direct dependency on sibling PAM config: `common-password`.
- Indirectly depends on modules referenced there (`pam_unix`, `pam_deny`, `pam_permit`).

**Integration role**
- Minimal adapter binding the `newusers` PAM service name to the shared password stack.
- Keeps service file simple while centralizing policy in `common-password`.

**Risks / caveats**
- If include resolution differs in test harness/chroot, service behavior may fail or bypass intended policy.
- Any change in `common-password` immediately affects `newusers` behavior; coupling is intentional but tight.

**Study notes**
- For debugging `newusers` auth failures in this fixture, inspect include resolution first, then module stack outcomes from `common-password`.

