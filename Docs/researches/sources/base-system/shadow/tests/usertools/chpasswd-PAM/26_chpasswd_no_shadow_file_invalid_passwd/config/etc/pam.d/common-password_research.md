# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/26_chpasswd_no_shadow_file_invalid_passwd/config/etc/pam.d/common-password

Source group: `group-007648-966c6eb211f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/26_chpasswd_no_shadow_file_invalid_passwd/config/etc/pam.d/chpasswd`

**Purpose**
- Service-specific PAM entry for `chpasswd` in this test fixture.
- It delegates all password-change logic to shared policy via `@include common-password`.

**Important symbols/configuration**
- `@include common-password`: pulls in the common password stack rather than defining modules inline.

**Dependencies**
- PAM include mechanism.
- The sibling `common-password` file in this fixture path.

**Integration role**
- Acts as the `chpasswd` PAM hook point for this test case.
- Keeps the service file minimal so behavior is controlled by the shared password stack.

**Risks**
- Behavior is fully indirect; any change in `common-password` changes `chpasswd` behavior.
- Include resolution must match expected PAM config layout in the test environment.

**Study notes**
- For debugging, start from this file, then follow `common-password` to understand actual module flow.

---

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/26_chpasswd_no_shadow_file_invalid_passwd/config/etc/pam.d/common-password`

**Purpose**
- Defines the password module stack used by `chpasswd` (via include).
- Provides primary auth module, explicit failure fallback, and final permit priming.

**Important symbols/configuration**
- `password [success=1 default=ignore] pam_unix.so obscure md5`
  - Primary module: `pam_unix.so`.
  - Options: `obscure`, `md5`.
  - Control: on success, skip next rule (`success=1`); otherwise ignore by default.
- `password requisite pam_deny.so`
  - Immediate hard failure if reached.
- `password required pam_permit.so`
  - Ensures a success value exists if flow reaches here.

**Dependencies**
- PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Underlying Unix account/password data sources used by `pam_unix`.

**Integration role**
- Central policy block for password changes in this test fixture.
- Determines how `chpasswd` reacts when `pam_unix` succeeds or fails in the test scenario.

**Risks**
- `md5` is cryptographically weak (legacy compatibility setting).
- Stack semantics are sensitive to PAM control flags; small edits can invert pass/fail behavior.
- In edge cases where account files are missing/malformed, final behavior hinges on how `pam_unix` returns control states.

**Study notes**
- Trace order precisely: `pam_unix` → (success skip deny) or (fall through deny) → `pam_permit`.
- This is a classic minimal PAM stack pattern useful for reproducing deterministic pass/fail paths in tests.

