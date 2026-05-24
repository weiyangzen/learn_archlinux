# Research: sources/base-system/shadow/tests/newusers/19_update_keep-old-home/config/etc/pam.d/common-password

Source group: `group-006672-65015d0cde61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/19_update_keep-old-home/config/etc/pam.d/common-password`

**Purpose**
- Defines the shared PAM password-change stack used by services that include `common-password`.
- In this test fixture, it models a Debian/Ubuntu-style managed PAM layout (`pam-auth-update` style blocks).

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module: `pam_unix.so` with `obscure` checks enabled.
  - Control flag `[success=1 ...]` skips the next rule on success.
- `password requisite pam_deny.so`
  - Immediate hard fail if reached.
- `password required pam_permit.so`
  - Ensures a success code exists when stack control-flow jumps around.
- Comments note management expectations via `pam-auth-update` and historical options context.

**Dependencies**
- PAM runtime and modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- External policy behavior from PAM/NSS/user DB state during password updates.

**Integration role**
- Acts as the shared include target for service-specific PAM files (including `newusers` in this fixture).
- Provides deterministic password stack behavior for the test scenario around `newusers` updates.

**Risks**
- `pam_permit.so` can mask stack-design mistakes if ordering/control flags are wrong.
- `obscure` policy differences across PAM versions/distros can make tests less portable.
- If module availability differs in CI/runtime, password operations may fail unexpectedly.

**Study notes**
- Verify exact semantics of `[success=1 default=ignore]` in PAM control syntax.
- Compare fixture intent with real distro defaults to detect divergence.
- Confirm whether test expectations depend on `obscure`-specific rejection behavior.

---

### FILE: `sources/base-system/shadow/tests/newusers/19_update_keep-old-home/config/etc/pam.d/newusers`

**Purpose**
- Service PAM config for Shadow `chpasswd`/`newusers` password-setting path in this test.
- Keeps service config minimal by delegating to shared policy.

**Important symbols / configuration**
- `@include common-password`
  - Imports the full password stack from `common-password`.

**Dependencies**
- Depends directly on presence and correctness of `common-password`.
- Indirectly depends on all modules referenced there (`pam_unix`, `pam_deny`, `pam_permit`).

**Integration role**
- Binds `newusers` operations in this fixture to the shared password policy.
- Ensures test behavior is driven by common policy rather than service-local overrides.

**Risks**
- Any change in `common-password` immediately changes `newusers` behavior.
- Missing/incorrect include resolution breaks password update flow for this service.

**Study notes**
- For debugging test failures, inspect `common-password` first since `newusers` has no local logic.
- Validate include path resolution rules in the PAM loader used by the test harness.

