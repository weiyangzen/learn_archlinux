# Research: sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config_chroot/etc/pam.d/common-password

Source group: `group-004676-59eee4627312`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config_chroot/etc/pam.d/chpasswd`

### Purpose
Service-specific PAM entry for Shadow’s `chpasswd` in a chrooted test fixture. It delegates password policy/auth logic to shared config via `@include common-password`.

### Important symbols / configuration
- `@include common-password`: pulls in the common password stack instead of defining modules locally.

### Dependencies
- PAM include mechanism (`pam.d` syntax).
- The sibling file `common-password` must exist and be valid.

### Integration role
- Acts as the minimal bridge between `chpasswd` and the reusable password module chain.
- Keeps this test’s `chpasswd` policy aligned with the shared stack used by other services in the fixture.

### Risks
- If `common-password` is missing or edited unexpectedly, `chpasswd` behavior changes or fails.
- No service-local override here, so all semantics are inherited; this can hide service-specific regressions.

### Study notes
- This file is intentionally tiny; most behavior lives in `common-password`.
- In debugging, inspect included file first before suspecting `chpasswd`-local PAM issues.

---

## FILE: `sources/base-system/shadow/tests/chroot/chpasswd/02_chpasswd--root_pam/config_chroot/etc/pam.d/common-password`

### Purpose
Defines the shared PAM password-change stack used by services that include it (here, `chpasswd` in the test chroot). Mimics Debian/Ubuntu-style `common-password` layout.

### Important symbols / configuration
- `password [success=1 default=ignore] pam_unix.so obscure sha512`
  - Primary module for password updates.
  - `sha512`: use salted SHA-512 hashing.
  - `obscure`: enable additional password quality checks from `pam_unix`.
  - Control flag `[success=1 default=ignore]`: on success, skip one following rule; otherwise ignore and continue.
- `password requisite pam_deny.so`
  - Hard-fail fallback if no prior module succeeded.
- `password required pam_permit.so`
  - Ensures positive stack state when appropriate; standard pam-auth-update scaffold pattern.

### Dependencies
- PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Underlying libc/crypt support for SHA-512 hashes.
- Included by service files (e.g., `pam.d/chpasswd`) rather than invoked directly.

### Integration role
- Central policy point for password changes in this fixture.
- Lets multiple services share identical password semantics, reducing per-service config duplication in tests.

### Risks
- `obscure` can introduce environment-sensitive failures in automated tests (password complexity expectations).
- `sha512` may diverge from systems using newer hash defaults (e.g., yescrypt), so behavior may not match modern distro defaults.
- Control-flow mistakes in PAM stacks are subtle; changing jump semantics (`success=1`) can silently alter allow/deny outcomes.

### Study notes
- The ordering is critical: primary auth module, deny fallback, then permit normalization.
- For test analysis, verify expected outcomes by tracing PAM return codes through this exact control flow.
- Comments indicate this format is typically `pam-auth-update` managed; this fixture appears to pin a static snapshot for reproducible tests.

