# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/03_chpasswd_no_shadow_file/config/etc/pam.d/common-password

Source group: `group-007568-0ccdaede258d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/03_chpasswd_no_shadow_file/config/etc/pam.d/chpasswd`

### Purpose
Service-specific PAM entry for Shadow’s `chpasswd` test fixture. It delegates all password-change policy to `common-password`.

### Important symbols / configuration
- `@include common-password`
  - Pulls in the shared password stack from `etc/pam.d/common-password`.

### Dependencies
- Depends on PAM include processing and the existence of `common-password` in the same fixture tree.
- Indirectly depends on whatever modules `common-password` loads (`pam_unix.so`, `pam_deny.so`, `pam_permit.so`).

### Integration role
- This is the binding point between `chpasswd` and the shared password module stack in this test scenario (`03_chpasswd_no_shadow_file`).
- Keeps service file minimal so behavior is controlled centrally via `common-password`.

### Risks
- If include resolution fails, `chpasswd` PAM auth path breaks immediately.
- Behavior is highly coupled to `common-password`; changes there alter this service without local visibility.

### Study notes
- For this test, almost all meaningful PAM behavior is in `common-password`; this file is just the hook.

---

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/03_chpasswd_no_shadow_file/config/etc/pam.d/common-password`

### Purpose
Defines the shared password-changing PAM stack used by `chpasswd` in the fixture.

### Important symbols / configuration
- `password [success=1 default=ignore] pam_unix.so obscure md5`
  - Primary module for Unix password updates.
  - `obscure`: enables stronger password quality checks in `pam_unix`.
  - `md5`: requests MD5 hashing (legacy/weak by modern standards, but common in older compatibility tests).
  - Control syntax `[success=1 default=ignore]`: on success, skip next rule; otherwise ignore and continue.
- `password requisite pam_deny.so`
  - Hard fail fallback if prior module path did not yield acceptable success flow.
- `password required pam_permit.so`
  - Ensures a positive return path is available; used to avoid “no success code set” style failures after control jumps.

### Dependencies
- PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Underlying NSS/user database and password backend behavior used by `pam_unix`.
- Test environment state implied by directory name (`no_shadow_file`) may affect `pam_unix` outcomes.

### Integration role
- Central policy stack reused by service-specific PAM files (here, `chpasswd`).
- Encodes success/fallback semantics for password updates in this test case.

### Risks
- `md5` is cryptographically outdated; acceptable for fixture realism, risky in real deployments.
- Stack control flow is nontrivial; small edits to control flags/order can invert pass/fail behavior.
- In a no-`/etc/shadow` scenario, `pam_unix` error handling becomes critical and may vary by system/library build.

### Study notes
- To understand expected test results, trace PAM control flow exactly:
  1. `pam_unix` attempt.
  2. Conditional jump behavior on success.
  3. `pam_deny` fallback path.
  4. Final `pam_permit` return shaping.

