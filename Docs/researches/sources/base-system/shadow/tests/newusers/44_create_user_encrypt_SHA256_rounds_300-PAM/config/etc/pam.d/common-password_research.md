# Research: sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/config/etc/pam.d/common-password

Source group: `group-006772-e7a958cec3e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/config/etc/pam.d/common-password`

- **Purpose**
  - Defines the shared PAM password-change stack used by services that include `common-password`.
  - In this test fixture, it enforces `pam_unix` hashing with **SHA-256** and explicit `rounds=300`.

- **Important symbols / configuration**
  - `password [success=1 default=ignore] pam_unix.so obscure sha256 rounds=300`
    - Primary password module.
    - `sha256 rounds=300` is the key test parameter (controls hash algorithm and iteration count).
    - `obscure` enables extra password quality checks in `pam_unix`.
    - Control syntax `[success=1 default=ignore]` skips one following stack entry on success.
  - `password requisite pam_deny.so`
    - Hard fail fallback if prior modules do not succeed.
  - `password required pam_permit.so`
    - Ensures a success path is present to avoid failure from missing positive return state.

- **Dependencies**
  - PAM runtime and module loader.
  - `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
  - Inclusion by service-specific PAM files (here, `newusers` via `@include common-password`).

- **Integration role in this test**
  - Acts as the core policy file for the test case `44_create_user_encrypt_SHA256_rounds_300-PAM`.
  - Drives expected password hash characteristics when user passwords are set through shadow tooling using PAM.

- **Risks / edge considerations**
  - Very low `rounds=300` may be intentionally test-focused but weak for production security.
  - Behavior depends on PAM control-flow semantics; incorrect edits can silently bypass or hard-fail password changes.
  - Comments indicate `pam-auth-update` ownership in typical systems; manual edits may be overwritten in real deployments.

- **Study notes**
  - Verify resulting password hashes (e.g., in `/etc/shadow`) reflect SHA-256 and configured rounds.
  - Confirm control-flow effect of `[success=1 ...]` with PAM docs/manpages when troubleshooting unexpected stack outcomes.

## FILE: `sources/base-system/shadow/tests/newusers/44_create_user_encrypt_SHA256_rounds_300-PAM/config/etc/pam.d/newusers`

- **Purpose**
  - Service-specific PAM config for shadow `chpasswd`/`newusers` password operations in this fixture.

- **Important symbols / configuration**
  - `@include common-password`
    - Delegates all password policy/behavior to `common-password`.

- **Dependencies**
  - PAM include mechanism.
  - Presence and correctness of `common-password` in the same PAM config set.

- **Integration role in this test**
  - Connects the `newusers`/`chpasswd` path to the SHA-256 + rounds policy defined in `common-password`.
  - Keeps service file minimal while centralizing hashing behavior in shared config.

- **Risks / edge considerations**
  - If include resolution fails or points to a different file, test expectations break.
  - No local overrides here; all behavior changes must come from `common-password`.

- **Study notes**
  - For debugging, inspect include expansion order and ensure the active stack contains the intended `pam_unix.so sha256 rounds=300` line.

