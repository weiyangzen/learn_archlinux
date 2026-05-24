# Research: sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config_chroot/etc/pam.d/common-account

Source group: `group-004682-2ae46fc03ce1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config_chroot/etc/pam.d/chsh`

- Purpose: PAM service policy for Shadow `chsh` inside the chroot test fixture, especially validating root-driven shell changes.
- Important symbols/configuration: `auth required pam_shells.so` enforces current shell membership in `/etc/shells`; `auth sufficient pam_rootok.so` lets UID 0 pass auth without password; `@include common-auth`, `@include common-account`, `@include common-session` delegates to shared stacks.
- Dependencies: PAM include mechanism, modules `pam_shells.so`, `pam_rootok.so`, and referenced common files under `/etc/pam.d/`.
- Integration role: Entry point policy for `chsh`; combines service-specific checks with shared auth/account/session behavior used across the chrooted test environment.
- Risks: Rule order matters; if `pam_shells.so` fails, root bypass via `pam_rootok.so` may not rescue depending on PAM control-flow semantics for `required` failures. Behavior can differ if `/etc/shells` is incomplete in test chroot.
- Study notes: This file encodes the key test intent comment-wise (“root can change shell without password”), but effective outcome depends on how the preceding `required` check is expected to interact with `sufficient`.

## `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config_chroot/etc/pam.d/common-account`

- Purpose: Shared account-authorization stack for included services in the test chroot.
- Important symbols/configuration: `account [success=1 new_authtok_reqd=done default=ignore] pam_unix.so`; fallback `account requisite pam_deny.so`; final `account required pam_permit.so`.
- Dependencies: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`; account data from `/etc/shadow`/NSS as implied by `pam_unix`.
- Integration role: Provides centralized account validity checks when `chsh` includes `common-account`.
- Risks: Highly synthetic stack; `pam_permit.so` priming can hide misconfiguration in minimal test fixtures if misunderstood. Real-world hardening modules are absent by design.
- Study notes: Control flags (`success=1`, `default=ignore`) are critical to understand jump behavior and why `pam_deny` is only hit when no prior success path is taken.

## `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config_chroot/etc/pam.d/common-auth`

- Purpose: Shared authentication stack used by service configs like `chsh`.
- Important symbols/configuration: `auth [success=1 default=ignore] pam_unix.so nullok_secure`; fallback `auth requisite pam_deny.so`; `auth required pam_permit.so` for positive stack return shaping.
- Dependencies: `pam_unix.so`, `pam_deny.so`, `pam_permit.so`; underlying passwd/shadow/NSS auth sources.
- Integration role: Baseline auth path after service-specific `auth` rules in `chsh`.
- Risks: `nullok_secure` can permit empty-password auth in secure-terminal contexts; acceptable in some fixtures but risky outside tests. Stack is permissive-by-structure if copied blindly.
- Study notes: This is a classic Debian/`pam-auth-update`-managed template pattern; useful for understanding default PAM flow but not a security-maximum profile.

## `sources/base-system/shadow/tests/chroot/chsh/01_chsh--root/config_chroot/etc/pam.d/common-session`

- Purpose: Shared session setup/teardown stack for included services.
- Important symbols/configuration: `session [default=1] pam_permit.so`; `session requisite pam_deny.so`; `session required pam_permit.so`; trailing `session required pam_unix.so`.
- Dependencies: `pam_permit.so`, `pam_deny.so`, `pam_unix.so`.
- Integration role: Ensures a minimal, mostly non-blocking session pipeline for chroot tests invoking PAM-aware tools.
- Risks: Very permissive session chain; if reused outside controlled tests it weakens defense-in-depth. Ordering/jump semantics can be non-obvious to reviewers.
- Study notes: Presence of both `pam_permit` and `pam_deny` demonstrates template control-flow scaffolding more than strict policy; this is primarily for predictable test behavior.

