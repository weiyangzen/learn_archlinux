# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/34_chpasswd-e_password_shadow_and_passwd/config/etc/pam.d/common-password

Source group: `group-007680-1b72f5d5ccf5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/chpasswd-PAM/34_chpasswd-e_password_shadow_and_passwd/config/etc/pam.d/chpasswd`

- **Purpose**: Service-specific PAM entrypoint for `chpasswd` in this test fixture; it delegates password policy/handling to shared `common-password`.
- **Important symbols/config**:
  - `@include common-password`: imports the password stack from the companion file.
- **Dependencies**:
  - PAM include semantics (`@include` support).
  - Presence of `common-password` in the same PAM config root.
- **Integration role**:
  - Connects Shadow’s `chpasswd` test execution to a controlled PAM stack, so behavior is determined by fixture-local `common-password` rather than host defaults.
- **Risks**:
  - `@include` is distro/PAM-layout sensitive; mismatched include behavior can make tests non-portable.
  - If include resolution differs, `chpasswd` may silently use unexpected policy.
- **Study notes**:
  - Verify how this test harness points PAM to `config/etc/pam.d` (vs system `/etc/pam.d`).
  - Compare with other test cases to see if `chpasswd` entry differs by scenario.

## `sources/base-system/shadow/tests/usertools/chpasswd-PAM/34_chpasswd-e_password_shadow_and_passwd/config/etc/pam.d/common-password`

- **Purpose**: Defines the password-module stack used by `chpasswd` in this case; effectively models a Debian-style `common-password`.
- **Important symbols/config**:
  - `password [success=1 default=ignore] pam_unix.so obscure`
  - `password requisite pam_deny.so`
  - `password required pam_permit.so`
  - Control-flow pattern: primary module jump, deny fallback, then permit priming.
- **Dependencies**:
  - PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
  - `pam_unix` option `obscure` for local complexity checks.
- **Integration role**:
  - Supplies the actual decision logic for password updates when invoked via `chpasswd` file include.
  - In this fixture, behavior is centered on `pam_unix` result handling and fallback semantics.
- **Risks**:
  - The control flag `[success=1 default=ignore]` is subtle; misreading jump behavior can cause false assumptions about deny/permit paths.
  - `obscure` policy can reject passwords in ways that vary with PAM/libc/version details.
  - Comments mention `pam-auth-update`; in test fixtures this may not apply, but could confuse maintenance if treated as live-managed config.
- **Study notes**:
  - Trace PAM stack evaluation order for `password` type with these control flags.
  - Cross-check expected `chpasswd -e` behavior against `pam_unix` handling of pre-hashed input in this specific Shadow test case.

