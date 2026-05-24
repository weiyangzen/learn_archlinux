# Research: sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000-PAM/config/etc/pam.d/common-password

Source group: `group-006765-fbd2b09b1e46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000-PAM/config/etc/pam.d/common-password`

- **Purpose**: Defines the shared PAM password-change stack used by services that include `common-password`; in this test fixture it forces password hashing via `sha256` with `rounds=3000`.
- **Important symbols/configuration**:
- `password [success=1 default=ignore] pam_unix.so obscure sha256 rounds=3000`
- `success=1` skips the next rule on success; `default=ignore` avoids hard failure on non-success paths.
- `obscure` enables additional password-quality checks in `pam_unix`.
- `sha256 rounds=3000` selects SHA-256 crypt with explicit cost factor.
- `password requisite pam_deny.so` hard-fails if reached.
- `password required pam_permit.so` ensures a positive terminal result path when control-flow jumps occur.
- **Dependencies**: Linux-PAM, PAM modules `pam_unix.so`, `pam_deny.so`, `pam_permit.so`, and inclusion from service-specific PAM files.
- **Integration role**: This is the core policy file consumed by `newusers` (via its PAM file) during password setting, making the test validate SHA-256/3000-round output behavior.
- **Risks**:
- Control-flag semantics are subtle; changing order/flags can invert pass/fail behavior.
- `rounds=3000` is intentionally low by modern standards; fine for deterministic tests, weak for production hardening.
- SHA-256 selection may differ from distro defaults (often stronger/newer schemes), so behavior is intentionally pinned.
- **Study notes**:
- Review PAM control syntax (`[success=1 default=ignore]`) and how jump offsets interact with fallback rules.
- Compare with default distro `common-password` templates to understand what is test-specific vs system-default.

## FILE: `sources/base-system/shadow/tests/newusers/43_create_user_encrypt_SHA256_rounds_3000-PAM/config/etc/pam.d/newusers`

- **Purpose**: Service-specific PAM entry for Shadow `chpasswd`/`newusers` password operations in this test.
- **Important symbols/configuration**:
- `@include common-password` delegates all password policy/crypto behavior to the shared stack.
- **Dependencies**: Requires the companion `common-password` file and PAM include support.
- **Integration role**: Connects `newusers` test execution to the SHA-256/3000-round policy defined above; this file is the bridge between tool invocation and hashing policy.
- **Risks**:
- If `common-password` path/content changes, test behavior changes indirectly.
- Minimal local config means debugging requires tracing included stack rather than this file itself.
- **Study notes**:
- Treat this as a thin wrapper; most behavior lives in included files.
- For failures, inspect included PAM stack first, then Shadow test harness expectations.

