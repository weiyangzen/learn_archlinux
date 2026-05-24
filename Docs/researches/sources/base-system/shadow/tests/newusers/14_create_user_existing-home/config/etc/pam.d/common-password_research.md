# Research: sources/base-system/shadow/tests/newusers/14_create_user_existing-home/config/etc/pam.d/common-password

Source group: `group-006652-40a924d837bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/14_create_user_existing-home/config/etc/pam.d/common-password`

**Purpose**
- Defines the shared PAM password-change stack used by services that include `common-password`.
- In this test fixture, it controls how password updates are validated and finalized during `newusers`/`chpasswd` flows.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module.
  - `success=1` skips the next rule on success (PAM control-flow jump).
  - `default=ignore` avoids hard failure for non-success defaults.
  - `obscure` enables additional password quality checks in `pam_unix`.
- `password requisite pam_deny.so`
  - Fails immediately if reached; acts as fallback deny when prior module did not succeed.
- `password required pam_permit.so`
  - Ensures a positive return state exists in stack evaluation; prevents “no success code set” style failures after control jumps.

**Dependencies**
- PAM framework and module binaries: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Included by service-specific PAM files (here, `pam.d/newusers`).

**Integration role**
- Serves as reusable policy block for password operations.
- `newusers` test scenario inherits this exact policy through `@include`, so test behavior depends on this stack semantics.

**Risks / edge cases**
- `obscure` can reject weak/generated passwords, causing test failures if test inputs don’t meet policy.
- Control flags (`success=1`) are order-sensitive; reordering lines can invert outcomes.
- Comments indicate typical `pam-auth-update` ownership; manual edits in real systems may be overwritten (less relevant in static test fixtures, but important for portability expectations).

**Study notes**
- Useful for understanding PAM jump logic (`[success=1 ...]`) versus hard-fail modules.
- This fixture models a minimal Debian-style `common-password` chain with explicit deny/permit tail behavior.

---

### FILE: `sources/base-system/shadow/tests/newusers/14_create_user_existing-home/config/etc/pam.d/newusers`

**Purpose**
- Service PAM config for Shadow’s `chpasswd` service path in this fixture.
- Delegates password policy entirely to shared `common-password`.

**Important symbols / configuration**
- `@include common-password`
  - Single integration directive; no service-specific overrides in this file.

**Dependencies**
- Depends directly on `etc/pam.d/common-password` in the same fixture tree.
- Indirectly depends on modules referenced there (`pam_unix`, `pam_deny`, `pam_permit`).

**Integration role**
- Connects `newusers`/`chpasswd` execution to the shared password stack used across services.
- Keeps scenario-specific PAM config minimal, isolating test behavior to common policy file content.

**Risks / edge cases**
- Any breakage or strictness in `common-password` propagates immediately here.
- No local fallback/override means debugging failures must focus on included stack.

**Study notes**
- This file is intentionally thin; analysis effort should focus on included policy files for behavior explanation.

