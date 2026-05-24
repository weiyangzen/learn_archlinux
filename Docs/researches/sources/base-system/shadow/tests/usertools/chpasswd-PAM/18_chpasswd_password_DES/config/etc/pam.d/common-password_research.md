# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/18_chpasswd_password_DES/config/etc/pam.d/common-password

Source group: `group-007616-bd560ca57d2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/18_chpasswd_password_DES/config/etc/pam.d/chpasswd`

### Purpose
Service-specific PAM entry for Shadow’s `chpasswd` test scenario. It delegates password-changing policy to shared `common-password`.

### Important symbols/configuration
- `@include common-password`: imports the shared password stack for this service.
- No local module lines here, so behavior is entirely defined by included file.

### Dependencies
- Requires PAM include support and a resolvable `common-password` file in the same PAM config set.
- Indirectly depends on modules referenced by `common-password` (notably `pam_unix.so`, `pam_deny.so`, `pam_permit.so`).

### Integration role
- Acts as the `chpasswd` service hook in this test fixture, wiring `chpasswd` into a Debian-style shared PAM policy.
- Keeps service file minimal so test variance can be driven by shared config.

### Risks
- If include resolution differs by environment, test behavior can break.
- Any change in `common-password` semantics directly changes `chpasswd` outcomes.

### Study notes
- For this test case, `chpasswd` itself does not define hashing/check policy; inspect `common-password` to understand all behavior.

---

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/18_chpasswd_password_DES/config/etc/pam.d/common-password`

### Purpose
Defines the password module stack used by services that include it (here: `chpasswd`) for this DES-oriented test fixture.

### Important symbols/configuration
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary module: `pam_unix.so` handles password change.
  - `obscure` enables stricter password quality checks.
  - No `md5` option is set; per comments, default falls back to “Unix crypt”.
- `password requisite pam_deny.so`
  - Immediate failure fallback if prior logic doesn’t produce success.
- `password required pam_permit.so`
  - Primes stack with success if no module sets one, avoiding empty-success-path errors.
- Comments note Debian `pam-auth-update` structure (“Primary/Additional block”).

### Dependencies
- PAM framework control-flag semantics (`[success=1 default=ignore]`, `requisite`, `required`).
- Installed PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Underlying system `crypt` implementation affects resulting hash algorithm behavior.

### Integration role
- Central policy file reused by service-specific PAM files (`chpasswd` here).
- Encodes the effective password-change path and fallback logic for the test.

### Risks
- “Unix crypt” default may map to weak/legacy hashing (DES-like) depending platform/build; behavior can vary across distros/libcrypt variants.
- `obscure` checks can introduce test fragility if password inputs are borderline.
- Control-flow jump (`success=1`) is subtle; mis-editing can invert allow/deny behavior.

### Study notes
- To validate DES intent, confirm produced hashes and `crypt` backend at runtime, not just this config text.
- Read stack top-down with PAM control flags; effective result is not obvious without control-flow interpretation.

