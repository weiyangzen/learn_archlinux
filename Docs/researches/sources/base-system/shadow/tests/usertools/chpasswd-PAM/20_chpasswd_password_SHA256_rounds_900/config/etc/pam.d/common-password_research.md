# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/20_chpasswd_password_SHA256_rounds_900/config/etc/pam.d/common-password

Source group: `group-007624-6c681a17be7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/20_chpasswd_password_SHA256_rounds_900/config/etc/pam.d/chpasswd`

- **Purpose**: Service-specific PAM entry for Shadow’s `chpasswd` test fixture. It delegates password-change policy to shared config.
- **Important symbols/configuration**:
  - `@include common-password`: imports the password stack from `common-password`.
- **Dependencies**:
  - Hard dependency on sibling PAM file `common-password` in the same fixture tree.
  - Runtime dependency on Linux-PAM include semantics.
- **Integration role**:
  - Acts as the `chpasswd` service hook that binds `chpasswd` to the shared password module chain.
  - Keeps service file minimal so behavior is centralized in `common-password`.
- **Risks / caveats**:
  - Any test expectation for `chpasswd` hashing/policy is indirect; changes in `common-password` alter behavior.
  - If include resolution fails or filename differs, `chpasswd` policy effectively disappears.
- **Study notes**:
  - For this fixture, functional behavior is not in this file; inspect included stack first.
  - This file confirms the test is using PAM-managed password logic, not standalone `chpasswd` internals alone.

---

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/20_chpasswd_password_SHA256_rounds_900/config/etc/pam.d/common-password`

- **Purpose**: Shared PAM password stack used by included services (here, `chpasswd`) within the test config.
- **Important symbols/configuration**:
  - `password [success=1 default=ignore] pam_unix.so obscure`
    - Primary password module is `pam_unix.so`.
    - Control flag jumps over next rule on success (`success=1`), ignores default failures for control-flow handling.
    - `obscure` enables stricter password quality checks in `pam_unix`.
  - `password requisite pam_deny.so`
    - Fails immediately if reached; fallback hard deny.
  - `password required pam_permit.so`
    - Ensures positive completion state when control flow otherwise leaves no explicit success.
- **Dependencies**:
  - PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
  - Linux-PAM control-flag behavior and stack ordering.
- **Integration role**:
  - Central policy block for password update operations used by `@include` consumers.
  - Implements a typical `pam-auth-update` managed “Primary + fallback + permit priming” pattern.
- **Risks / caveats**:
  - Fixture name references `SHA256_rounds_900`, but this snippet shows no explicit hash algorithm/rounds options in `pam_unix.so` line; that setting may come from elsewhere or not be represented in this file.
  - `obscure` can cause password updates to fail based on complexity heuristics, potentially affecting deterministic tests if inputs vary.
- **Study notes**:
  - Control-flow semantics (`success=1`) are key to understanding why `pam_deny.so` may be skipped on success.
  - To validate SHA256/round behavior for this test case, cross-check other fixture files (e.g., `login.defs`, PAM args, or test harness inputs), since this file alone does not expose those parameters.

