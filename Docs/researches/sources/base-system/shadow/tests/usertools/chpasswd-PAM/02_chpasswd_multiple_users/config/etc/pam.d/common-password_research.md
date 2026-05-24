# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/02_chpasswd_multiple_users/config/etc/pam.d/common-password

Source group: `group-007564-6a3591db7e1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/02_chpasswd_multiple_users/config/etc/pam.d/chpasswd`

**Purpose**
- Service-specific PAM entry for `chpasswd` in this test fixture.
- Keeps policy minimal by delegating password-change behavior to shared config.

**Important symbols / configuration**
- `@include common-password`: imports the password stack from `common-password`.

**Dependencies**
- Depends directly on sibling PAM file `common-password`.
- Indirect runtime dependency on PAM modules referenced there (`pam_unix.so`, `pam_deny.so`, `pam_permit.so`).

**Integration role**
- Acts as the PAM hook point used by Shadow `chpasswd` during the `02_chpasswd_multiple_users` test scenario.
- Ensures `chpasswd` behavior is controlled centrally via included stack instead of duplicating rules.

**Risks**
- If include resolution fails or path differs in test environment, `chpasswd` PAM flow breaks.
- Any change in `common-password` semantics immediately affects this service.

**Study notes**
- This file is intentionally thin; meaningful auth behavior is in included stack.
- For debugging failures, inspect included file first, then PAM include handling in test harness/container setup.

---

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/02_chpasswd_multiple_users/config/etc/pam.d/common-password`

**Purpose**
- Defines shared PAM password-change policy used by service files (including `chpasswd`) in this test config.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Main password-changing module; `obscure` enables additional password quality checks in `pam_unix`.
  - Control flag jumps over next rule on success (`success=1`).
- `password requisite pam_deny.so`
  - Immediate failure fallback if no prior module succeeds.
- `password required pam_permit.so`
  - Ensures positive stack result when control flow skips/falls through; prevents “no success code set” style failures.
- Comments describe historical options (`md5`, `obscure`) and Debian/Ubuntu-style `pam-auth-update` layout.

**Dependencies**
- PAM framework password stack processing.
- Modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.

**Integration role**
- Core policy block consumed by `@include common-password` from service PAM files.
- In this test, it governs how multi-user `chpasswd` updates are accepted/denied.

**Risks**
- `obscure` can reject weak passwords and introduce test fragility if fixtures use borderline values.
- Control-flag logic is subtle; reordering modules can unintentionally allow/deny password changes.
- Environment differences in available PAM modules or defaults may change outcomes.

**Study notes**
- This is a classic Debian-derived “primary/fallback/permit” stack pattern.
- When analyzing test results, map each password update attempt to PAM control flow (`success=1` jump, deny fallback, permit finalization).

