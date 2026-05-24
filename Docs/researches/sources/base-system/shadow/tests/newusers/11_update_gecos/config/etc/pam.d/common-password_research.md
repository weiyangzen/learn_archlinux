# Research: sources/base-system/shadow/tests/newusers/11_update_gecos/config/etc/pam.d/common-password

Source group: `group-006640-c9f12d78954b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/11_update_gecos/config/etc/pam.d/common-password`

- **Purpose**
  - Defines the shared PAM password stack used by services in this test fixture.
  - Models a Debian/Ubuntu-style `common-password` file for password-change flows.

- **Important symbols / configuration**
  - `password [success=1 default=ignore] pam_unix.so obscure`
    - Primary module for password updates via `pam_unix`.
    - `obscure` enables stricter password checks.
    - Control flag skips the next rule on success (`success=1`).
  - `password requisite pam_deny.so`
    - Immediate hard failure if reached.
  - `password required pam_permit.so`
    - Ensures a success code can exist in edge flow paths (comment explains stack priming).
  - Commented structure indicates **pam-auth-update** managed “Primary/Additional” blocks.

- **Dependencies**
  - PAM framework and modules: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`.
  - Included by service-specific PAM files (here, `newusers` fixture file).

- **Integration role**
  - Acts as the shared password policy/mechanism layer for the `newusers` test service.
  - Provides deterministic stack behavior for test execution around account/password operations.

- **Risks / caveats**
  - Uses `obscure` only; no explicit hash option here (behavior depends on system defaults/build).
  - `pam_permit.so` is safe in this pattern only because `pam_deny.so` is before it; reordering would be risky.
  - This is test config; copying to production without review could weaken policy intent.

- **Study notes**
  - Key behavior is in PAM control flags and module order, not just module names.
  - For debugging test outcomes, trace rule flow with `success=1` jump semantics.

---

### `sources/base-system/shadow/tests/newusers/11_update_gecos/config/etc/pam.d/newusers`

- **Purpose**
  - Service-specific PAM config for Shadow’s `chpasswd`/`newusers` password-change path in this test case.

- **Important symbols / configuration**
  - `@include common-password`
    - Delegates the entire password stack to shared config.

- **Dependencies**
  - Depends directly on `etc/pam.d/common-password` in the same fixture tree.
  - Indirectly depends on modules declared there (`pam_unix`, `pam_deny`, `pam_permit`).

- **Integration role**
  - Entry point PAM service file that binds the `newusers` test operation to shared password policy.
  - Keeps service config minimal and centralizes policy in one include target.

- **Risks / caveats**
  - If include resolution differs in the test environment, behavior can diverge or fail.
  - Any change in `common-password` immediately affects this service (tight coupling by design).

- **Study notes**
  - For this fixture, most meaningful behavior is upstream in `common-password`; this file is a thin wiring layer.

