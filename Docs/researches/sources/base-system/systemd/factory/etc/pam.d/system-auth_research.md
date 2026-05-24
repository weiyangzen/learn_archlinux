# Research: sources/base-system/systemd/factory/etc/pam.d/system-auth

Source group: `group-008427-c4a35ed8abd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/factory/etc/pam.d/other`

### Purpose
Fallback PAM policy for services that do not have their own dedicated PAM stack. It delegates all major PAM phases to `system-auth`.

### Important symbols / configuration
- `auth include system-auth`
- `account include system-auth`
- `password include system-auth`
- `session include system-auth`

`include` means this file is a thin dispatcher; behavior is fully defined by `system-auth`.

### Dependencies
- Hard dependency on `etc/pam.d/system-auth` existing and being valid.
- Implicit dependency on PAM modules referenced by `system-auth`.

### Integration role
Acts as the default entrypoint in PAM config layout, ensuring unknown/unspecialized services still use the central authentication policy.

### Risks
- Any mistake in `system-auth` propagates to all consumers of `other`.
- If `system-auth` is missing or broken, fallback auth/account/session handling can fail broadly.

### Study notes
- This file is intentionally minimal; analysis focus should be on `system-auth`.
- In distro hardening reviews, `other` is mainly checked for correct delegation and no local overrides.

---

## `sources/base-system/systemd/factory/etc/pam.d/system-auth`

### Purpose
Central shared PAM stack template for auth/account/password/session flows. It is explicitly marked as a factory/default baseline that distributions should customize for secure deployment.

### Important symbols / configuration
- **Auth chain**
  - `-auth ... pam_systemd_home.so` with control map (`success=done`, multiple error mappings, `default=ignore`).
  - `auth sufficient pam_unix.so`
  - `auth required pam_deny.so` (fail-closed terminator).
- **Account chain**
  - `account required pam_nologin.so`
  - `-account ... pam_systemd_home.so` (home-backed account handling)
  - `account required pam_unix.so`
- **Password chain**
  - `-password sufficient pam_systemd_home.so`
  - `password sufficient pam_unix.so sha512 shadow try_first_pass`
  - `password required pam_deny.so`
- **Session chain**
  - Optional: `pam_keyinit.so revoke`, `pam_loginuid.so`, `pam_systemd_home.so`, `pam_systemd.so`
  - Required: `pam_unix.so`
- Leading `-` before module type indicates missing module should not be fatal for that line.

### Dependencies
- PAM modules: `pam_systemd_home.so`, `pam_unix.so`, `pam_deny.so`, `pam_nologin.so`, `pam_keyinit.so`, `pam_loginuid.so`, `pam_systemd.so`.
- System facilities tied to those modules (local UNIX auth DB/shadow, nologin state, systemd session/account integration).

### Integration role
Provides the shared policy consumed by multiple PAM service files (including `other`). It defines ordering and control semantics for both classic UNIX auth and systemd-home-aware paths.

### Risks
- File itself warns unmodified use is unsafe for production distributions.
- `sufficient` + ordering is security-critical; reordering can unintentionally bypass checks.
- Optional (`-` or `optional`) systemd modules may silently reduce features if unavailable.
- Uses `sha512` in `pam_unix` password line; policy may lag modern distro defaults if not reviewed.

### Study notes
- This is a template-like upstream baseline, not a complete distro-hardened policy.
- Key review points: control flags (`success=done`, `required`, `sufficient`), module order, and how fail-closed behavior is enforced via `pam_deny.so`.
- Compare downstream distro variants to understand practical hardening/customization patterns.

