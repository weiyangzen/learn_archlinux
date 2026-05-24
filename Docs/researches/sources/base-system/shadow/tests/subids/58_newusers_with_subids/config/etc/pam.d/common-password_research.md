# Research: sources/base-system/shadow/tests/subids/58_newusers_with_subids/config/etc/pam.d/common-password

Source group: `group-007208-2778fae0898b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/58_newusers_with_subids/config/etc/pam.d/common-password`

**Purpose**
Defines the shared PAM password-change stack used by service-specific PAM configs. In this fixture, it provides the password handling path that `newusers`/`chpasswd` will include.

**Important symbols / configuration**
- `password [success=1 default=ignore] pam_unix.so obscure`
  - Primary password module (`pam_unix`) with `obscure` policy checks.
  - Control syntax skips one following rule on success.
- `password requisite pam_deny.so`
  - Hard-fail fallback when prior modules do not succeed.
- `password required pam_permit.so`
  - Ensures a success code can exist in stack flow to avoid “no success set” errors.
- Comments indicate this file is typically managed via `pam-auth-update` and structured as “Primary” + “Additional” blocks.

**Dependencies**
- PAM runtime and modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
- Service files that `@include common-password`.

**Integration role**
Acts as a reusable policy anchor for password updates across services. In this test tree, it is indirectly consumed by `pam.d/newusers`, so `newusers` password setting behavior is governed here.

**Risks**
- Control-flow mistakes in PAM flags (`[success=1 default=ignore]`) can silently alter auth outcomes.
- `obscure` policy may cause test brittleness if test passwords do not satisfy checks.
- Divergence from distro-default pam-auth-update output can make fixture behavior differ from real systems.

**Study notes**
- Verify expected PAM stack evaluation order (`pam_unix` success jump, then deny/permit semantics).
- Cross-check with `pam_unix(8)` option behavior for `obscure`.
- In tests, confirm whether password complexity is intentionally constrained by this fixture.

---

## FILE: `sources/base-system/shadow/tests/subids/58_newusers_with_subids/config/etc/pam.d/newusers`

**Purpose**
Service-specific PAM config for Shadow `chpasswd`/`newusers` path in this fixture.

**Important symbols / configuration**
- `@include common-password`
  - Delegates password-change policy entirely to the shared stack.

**Dependencies**
- Local include target: `etc/pam.d/common-password`.
- PAM include processing support.

**Integration role**
Thin adapter file: binds `newusers` service to the shared password module chain, ensuring consistent policy reuse in this test scenario.

**Risks**
- If include resolution fails or path differs from runtime expectations, password handling for `newusers` breaks.
- Any change in `common-password` directly changes `newusers` behavior (tight coupling).

**Study notes**
- Treat this file as an integration pointer, not a logic source.
- For behavior analysis, inspect `common-password` first, then service invocation context in tests.

