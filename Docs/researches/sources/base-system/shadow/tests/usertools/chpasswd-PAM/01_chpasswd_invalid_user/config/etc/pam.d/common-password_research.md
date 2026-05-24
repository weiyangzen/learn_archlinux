# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/config/etc/pam.d/common-password

Source group: `group-007560-19494958a03f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/config/etc/pam.d/chpasswd`

- **Purpose**: Service-specific PAM entry for `chpasswd` in this test fixture (`01_chpasswd_invalid_user`).
- **Important config/symbols**:
  - `@include common-password`: delegates password-change auth logic to shared stack.
- **Dependencies**:
  - Requires sibling PAM file `common-password` in the same fixture path.
  - Runtime dependency on PAM include semantics and modules referenced by included file.
- **Integration role**:
  - Keeps `chpasswd` service file minimal; behavior is controlled centrally via `common-password`.
  - In this test, invalid-user behavior is indirectly determined by shared password modules, not by service-local rules.
- **Risks / edge cases**:
  - If include resolution differs across environments, test behavior can diverge.
  - No service-local hardening here; all control is inherited.
- **Study notes**:
  - Start debugging failures by expanding included stack (`common-password`) rather than this file.
  - Verify test harness points PAM to this fixture directory, not host `/etc/pam.d`.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/01_chpasswd_invalid_user/config/etc/pam.d/common-password`

- **Purpose**: Shared password PAM stack used by `chpasswd` test fixture; models Debian/Ubuntu-style `common-password`.
- **Important config/symbols**:
  - `password [success=1 default=ignore] pam_unix.so obscure md5`
  - `password requisite pam_deny.so`
  - `password required pam_permit.so`
  - Control flow: on `pam_unix` success, skip next line (`success=1`), avoiding `pam_deny`; otherwise `pam_deny` enforces failure.
- **Dependencies**:
  - PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
  - `pam_unix` behavior depends on system user/password databases available in test environment.
- **Integration role**:
  - Central policy block consumed by `chpasswd` via include.
  - Determines whether password change attempts succeed/fail and how return codes propagate through PAM stack.
- **Risks / edge cases**:
  - Uses `md5`, which is legacy/weak; likely intentional for compatibility simulation, but security-weak in real systems.
  - `pam_permit.so` can mask “no success code set” situations by forcing a positive status; control flags must be interpreted carefully in tests.
  - Test outcomes may vary if module availability/options differ from expected PAM build.
- **Study notes**:
  - For invalid-user case analysis, inspect `pam_unix` return for unknown account and confirm `pam_deny` is reached (not skipped).
  - Map expected `chpasswd` exit code/messages to PAM result chain for precise assertions.

