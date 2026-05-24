# Research: sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512-PAM/config/etc/pam.d/common-password

Source group: `group-006758-80ff073d8af7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512-PAM/config/etc/pam.d/common-password`

**Purpose**
- Defines the shared PAM password-change stack used by services that include `common-password`.
- In this test fixture, it forces password handling through `pam_unix` with SHA-512 hashing.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure sha512`
  - `sha512`: use SHA-512 for password hashes.
  - `obscure`: enable legacy/basic password quality checks in `pam_unix`.
  - Control flag `[success=1 default=ignore]`: on success, skip next rule.
- `password requisite pam_deny.so`
  - Hard fail fallback if previous module path did not succeed.
- `password required pam_permit.so`
  - Ensures a positive result is present after stack jumps.
- Comments indicate file is typically managed by `pam-auth-update`.

**Dependencies**
- PAM core + modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Service-level PAM files that `@include` this file.

**Integration role**
- Serves as the reusable password policy backend for the Shadow test scenario (`newusers`/`chpasswd` path), ensuring SHA-512 behavior under PAM.

**Risks / caveats**
- Because of `requisite pam_deny.so`, any non-success path from `pam_unix` fails immediately.
- `obscure` checks are limited/legacy; acceptable for fixture realism, not modern policy hardening.
- Since this file is usually auto-managed, manual edits may be overwritten in real systems.

**Study notes**
- Control-flow intent: `pam_unix` success skips `pam_deny`; failure falls into `pam_deny` and aborts.
- This fixture appears tailored to validate SHA-512-encrypted user creation via PAM.

---

### FILE: `sources/base-system/shadow/tests/newusers/42_create_user_encrypt_SHA512-PAM/config/etc/pam.d/newusers`

**Purpose**
- Defines PAM config for the Shadow service entry used in this fixture and delegates password handling to shared policy.

**Important symbols / configuration**
- `@include common-password`
  - Pulls in the full password module stack from `common-password`.

**Dependencies**
- Directly depends on `config/etc/pam.d/common-password` in this fixture.
- Indirectly depends on modules referenced there (`pam_unix`, `pam_deny`, `pam_permit`).

**Integration role**
- Binds the `newusers` service path to the SHA-512 password policy configured in `common-password`.
- Keeps service file minimal while centralizing password logic.

**Risks / caveats**
- Behavior is entirely inherited; any change in `common-password` changes `newusers` outcomes.
- If include resolution fails or file is missing, password operations for this service will fail.

**Study notes**
- This file is intentionally thin: it is a wiring layer, not a policy definition layer.
- Useful for tests that want one policy source shared across multiple PAM service entries.

