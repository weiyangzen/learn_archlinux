# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/28_chpasswd_no_shadow_file_2nd_invalid_passwd_entry/config/etc/pam.d/common-password

Source group: `group-007656-78ded28e9896`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/28_chpasswd_no_shadow_file_2nd_invalid_passwd_entry/config/etc/pam.d/chpasswd`

- **Purpose**
  - Service-specific PAM entry for `chpasswd` in this test fixture.
  - Delegates password-changing policy to shared config via `@include common-password`.

- **Important symbols/config**
  - `@include common-password`: pulls in the common password stack instead of defining local modules.

- **Dependencies**
  - Linux-PAM include processing.
  - The sibling `common-password` file to define actual module behavior.

- **Integration role**
  - Minimal shim binding Shadow’s `chpasswd` service name to the shared password PAM stack used in this test case.

- **Risks**
  - Behavior is entirely indirect; any change in `common-password` changes `chpasswd` semantics.
  - If include resolution fails/mispaths, `chpasswd` PAM handling breaks.

- **Study notes**
  - For this test, real decision logic is not here; inspect `common-password` for pass/fail flow.

---

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/28_chpasswd_no_shadow_file_2nd_invalid_passwd_entry/config/etc/pam.d/common-password`

- **Purpose**
  - Defines the shared PAM password stack used by `chpasswd` in this fixture.

- **Important symbols/config**
  - `password [success=1 default=ignore] pam_unix.so obscure md5`
    - Primary password update module.
    - Control flag: on success, skip next rule; on non-success, treat as ignore and continue.
  - `password requisite pam_deny.so`
    - Hard fail fallback when prior module did not succeed.
  - `password required pam_permit.so`
    - Ensures a positive result is present in stack flow after successful path.
  - Options:
    - `md5` (legacy hash choice).
    - `obscure` (policy checks via `pam_unix`).

- **Dependencies**
  - PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
  - PAM control-flag semantics (`success=1`, `default=ignore`, `requisite`, `required`).

- **Integration role**
  - Central policy block included by `chpasswd`; it determines whether password update attempts pass/fail in this test scenario.

- **Risks**
  - `md5` is cryptographically weak (acceptable in historical/test contexts, risky in real deployments).
  - `obscure` behavior can vary with PAM/libc versions and policy expectations.
  - Stack logic is subtle; misreading jump semantics can cause false assumptions in tests.

- **Study notes**
  - Trace execution as:
    1. `pam_unix` success -> skip `pam_deny` -> run `pam_permit` -> overall success path.
    2. `pam_unix` non-success/ignored -> hit `pam_deny` (`requisite`) -> immediate failure.
  - Comments indicate Debian/Ubuntu-style `pam-auth-update` managed layout, which helps explain block structure and naming.

