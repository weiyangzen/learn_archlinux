# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/29_chpasswd-e_no_shadow_entry/config/etc/pam.d/common-password

Source group: `group-007660-15473d90ff16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/29_chpasswd-e_no_shadow_entry/config/etc/pam.d/chpasswd`

**Purpose**
- Service-specific PAM entrypoint for Shadow’s `chpasswd` test fixture.
- Delegates password-change policy to shared `common-password` rules via `@include`.

**Important symbols / configuration**
- `@include common-password`: pulls in the shared password module stack; this file itself defines no modules.

**Dependencies**
- Depends on PAM include resolution for `common-password`.
- Indirectly depends on whatever modules are declared in the included file (here: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`).

**Integration role**
- In this test case (`29_chpasswd-e_no_shadow_entry`), it wires `chpasswd` to a deterministic PAM policy without embedding policy details in the service file.

**Risks**
- If `common-password` is missing or altered, `chpasswd` behavior changes immediately.
- Minimal local safeguards; all control is externalized to include target.

**Study notes**
- Treat this as a thin adapter file; meaningful behavior analysis must focus on `common-password`.

---

## FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/29_chpasswd-e_no_shadow_entry/config/etc/pam.d/common-password`

**Purpose**
- Shared PAM password stack used by services (including this test’s `chpasswd`) for password update/auth policy.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary module; on success, skip next rule (`success=1` jump behavior).
  - `obscure` enables additional password-quality checks in `pam_unix`.
- `password requisite pam_deny.so`
  - Hard fail fallback if prior modules do not yield acceptable result.
- `password required pam_permit.so`
  - Ensures a positive stack return path when no module sets success (per file comment intent).

**Dependencies**
- PAM framework control-flag semantics (`[success=1 default=ignore]`, `requisite`, `required`).
- Runtime PAM modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.

**Integration role**
- Central password-policy block included by service-specific PAM files; in this test, it defines exactly how `chpasswd` password operations are evaluated.

**Risks**
- Control-flow is subtle: jump logic plus deny/permit ordering is easy to misread.
- `obscure` can cause password changes to fail due to quality checks, which may affect test expectations.
- Comments mention `pam-auth-update` management; manual edits may diverge from generated/default distro policy behavior.

**Study notes**
- For behavior tracing, evaluate module return codes with PAM control syntax, not just module order.
- This fixture appears intentionally close to Debian-style default `common-password`, useful for realistic integration testing.

