# Research: sources/base-system/shadow/tests/newusers/02_update_password/config/etc/pam.d/common-password

Source group: `group-006604-6765dec4eb44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/02_update_password/config/etc/pam.d/common-password`

**Purpose**
- Defines the shared PAM password stack used by services that change passwords in this test fixture.
- Emulates a Debian/Ubuntu-style `common-password` managed by `pam-auth-update`.

**Important symbols/configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password-change module (`pam_unix`), with `obscure` quality checks enabled.
  - Control flag `success=1` skips the next rule on success.
- `password requisite pam_deny.so`
  - Immediate hard-fail fallback if prior modules did not succeed.
- `password required pam_permit.so`
  - Forces a non-error stack result if no module set success; used as stack priming in this layout.
- Comments explicitly state this is a per-package block pattern from `pam-auth-update`.

**Dependencies**
- Linux-PAM framework and module ABI.
- `pam_unix.so`, `pam_deny.so`, `pam_permit.so` shared objects available in PAM module path.
- Service files that `@include common-password`.

**Integration role**
- Serves as the central password policy/mechanism file for the test configuration under `shadow/tests/newusers/...`.
- Expected to be consumed by service-specific PAM files (here, `newusers`).

**Risks**
- No explicit modern hash option in this file (comments mention `md5`, default crypt behavior), so effective hash policy depends on system defaults/module config.
- `pam_permit.so` is safe only in this specific control-flow pattern; misordering or extra modules could accidentally weaken behavior.
- Test outcomes may differ across systems if PAM defaults/modules differ.

**Study notes**
- Key to understand: PAM control flow (`success=1`, `requisite`, `required`) determines whether denial path is hit.
- This file is mostly a fixture baseline, not a full production hardening example.

---

### FILE: `sources/base-system/shadow/tests/newusers/02_update_password/config/etc/pam.d/newusers`

**Purpose**
- PAM service definition for Shadow’s `chpasswd`/`newusers` password update path in this test case.

**Important symbols/configuration**
- `@include common-password`
  - Delegates all password handling to the shared stack file above.

**Dependencies**
- Inclusion mechanism supported by PAM parser.
- Presence of `common-password` in the same PAM config tree.

**Integration role**
- Thin service wrapper: binds the `newusers` service name to the shared password policy stack.
- Keeps service config minimal so tests focus on shared policy behavior.

**Risks**
- If `common-password` is missing or changed, this service behavior changes entirely.
- Service-specific constraints are absent here; all enforcement comes from included stack.

**Study notes**
- For debugging failures in this service, inspect `common-password` first; `newusers` file itself has no independent logic.

