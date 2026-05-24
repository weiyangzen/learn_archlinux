# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/19_chpasswd_password_SHA256/config/etc/pam.d/common-password

Source group: `group-007620-d2e1aec8275a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/19_chpasswd_password_SHA256/config/etc/pam.d/chpasswd`
**Purpose**
- Service-specific PAM entry for `chpasswd` in this test fixture.
- Delegates all password-change policy to shared `common-password` via `@include`.

**Important symbols/configuration**
- `@include common-password`: pulls in the full password module stack from the companion file.

**Dependencies**
- Hard dependency on `config/etc/pam.d/common-password`.
- Runtime dependency on PAM include processing semantics.

**Integration role**
- Acts as the `chpasswd` PAM hook point in the Shadow test case (`...password_SHA256...`), with behavior fully determined by included common policy.

**Risks**
- Very thin file: any missing/misnamed `common-password` breaks password-update auth flow.
- No service-local override; all behavior changes must happen in included file.

**Study notes**
- Start analysis from `common-password`; this file is only wiring.

---

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/19_chpasswd_password_SHA256/config/etc/pam.d/common-password`
**Purpose**
- Defines the shared PAM password stack used by services (including `chpasswd`) in this test config.
- Implements a standard Debian/Ubuntu-style `pam-auth-update` primary/fallback/additional block layout.

**Important symbols/configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module is `pam_unix.so`.
  - `obscure` enables stronger password-quality checks.
  - Control flag jumps over next rule on success (`success=1`).
- `password requisite pam_deny.so`
  - Immediate hard-fail fallback if prior modules do not succeed.
- `password required pam_permit.so`
  - Ensures stack can return success when appropriate control-flow jumps occur.

**Dependencies**
- PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- External password-hash defaults are not explicitly set here (no explicit `sha256` option in this file).

**Integration role**
- Central policy consumed by `chpasswd` through `@include`; effectively controls whether password changes pass/fail and what checks are applied.

**Risks**
- Hash algorithm for a `...SHA256...` test is implicit, not declared in this file; outcome may depend on broader system/test defaults.
- `obscure` can cause environment-dependent failures if test passwords do not meet complexity expectations.

**Study notes**
- To confirm SHA256 behavior, inspect adjacent test config (e.g., `login.defs`, PAM module args, or test harness env) rather than this file alone.
- Control-flow semantics (`success=1`, `requisite`, `required`) are key for debugging unexpected pass/fail results.

