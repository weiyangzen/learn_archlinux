# Research: sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/config/etc/pam.d/common-password

Source group: `group-006751-6c151f8473ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/config/etc/pam.d/common-password`

**Purpose**
Defines the password-change PAM stack used by this test fixture, with `pam_unix` configured for SHA-256 hashing.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure sha256`
  - Uses `pam_unix` for password updates.
  - `sha256` selects SHA-256 password hashing.
  - `obscure` enables extra password quality checks in `pam_unix`.
  - Control mapping (`success=1`) skips the next rule on success.
- `password requisite pam_deny.so`
  - Immediate hard failure if reached.
- `password required pam_permit.so`
  - Ensures a positive stack result path when prior modules jump/ignore.

**Dependencies**
- PAM framework behavior (stack control flags and module return handling).
- `pam_unix.so`, `pam_deny.so`, `pam_permit.so` availability in the test environment.

**Integration role**
- Acts as shared password policy backend for service-specific PAM files in this test setup.
- Directly affects how `newusers`/`chpasswd` password setting is validated in the SHA256-PAM scenario.

**Risks / edge cases**
- Semantics are sensitive to PAM control-flag behavior; small ordering/control changes can invert outcome.
- `obscure` may reject weak test passwords, causing failures unrelated to hashing algorithm.
- Uses explicit `sha256`; environments defaulting to stronger schemes (e.g., yescrypt/SHA512) may differ from real systems.

**Study notes**
- Key test intent appears to be forcing deterministic SHA-256 hashing path via PAM, not default distro policy.
- Understand `success=1` jump logic before modifying stack rules.

---

### FILE: `sources/base-system/shadow/tests/newusers/41_create_user_encrypt_SHA256-PAM/config/etc/pam.d/newusers`

**Purpose**
Service-specific PAM entry for Shadow `chpasswd`/`newusers` path in this fixture.

**Important symbols / configuration**
- `@include common-password`
  - Delegates password-change behavior entirely to `common-password`.

**Dependencies**
- Requires the sibling `common-password` file to be present and valid.
- Depends on PAM include resolution rules.

**Integration role**
- Connects the `newusers` service to the SHA256-configured shared password stack.
- Minimal wrapper that ensures this service inherits the intended hashing/policy behavior.

**Risks / edge cases**
- Any missing/misconfigured include target breaks authentication flow for this service.
- No local overrides; all behavior changes must be done in `common-password`.

**Study notes**
- This file is intentionally thin; meaningful behavior for this work item is centralized in `common-password`.

