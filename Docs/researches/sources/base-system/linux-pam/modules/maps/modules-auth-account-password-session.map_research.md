# Research: sources/base-system/linux-pam/modules/maps/modules-auth-account-password-session.map

Source group: `group-003716-d121ee92f1fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/linux-pam/modules/maps/modules-account-session.map`
- **Purpose:** Linker version script for PAM modules that implement both `account` and `session` hooks.
- **Important symbols/config:** Exports only `pam_sm_acct_mgmt`, `pam_sm_open_session`, `pam_sm_close_session`; `local: *;` hides everything else.
- **Dependencies:** Linux-PAM module ABI expects these exact symbol names/signatures.
- **Integration role:** Used at build/link time (typically via `--version-script`) so the produced module exposes only callable PAM service entry points.
- **Risks:** Missing one listed hook breaks runtime dispatch for that management group; accidental over-export (if script not applied) can leak internals and increase symbol-collision risk.
- **Study notes:** Good example of strict symbol-surface minimization for multi-capability PAM modules.

## `sources/base-system/linux-pam/modules/maps/modules-account.map`
- **Purpose:** Visibility map for account-only PAM modules.
- **Important symbols/config:** Only `pam_sm_acct_mgmt` is global; all other symbols are local.
- **Dependencies:** Depends on PAM’s account-management entrypoint contract.
- **Integration role:** Ensures account modules present a minimal ABI to `libpam`.
- **Risks:** If module code implements extra hooks but this map is used, those hooks will not be exported/callable.
- **Study notes:** Narrowest account profile; useful baseline for single-function modules.

## `sources/base-system/linux-pam/modules/maps/modules-auth-account-password-session.map`
- **Purpose:** Full-feature map for modules implementing auth, account, password, and session families.
- **Important symbols/config:** Exports `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt`, `pam_sm_chauthtok`, `pam_sm_open_session`, `pam_sm_close_session`; hides all else.
- **Dependencies:** Full Linux-PAM service module ABI across all major management groups.
- **Integration role:** One map can be reused by broad “all hooks” modules to keep exported ABI explicit.
- **Risks:** Any mismatch between implemented and exported hooks causes partial feature loss at runtime.
- **Study notes:** This is effectively the superset profile; other maps are subsets of this symbol set.

## `sources/base-system/linux-pam/modules/maps/modules-auth-account-password.map`
- **Purpose:** Map for modules supporting auth + account + password (no session hooks).
- **Important symbols/config:** Exports `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt`, `pam_sm_chauthtok`; localizes everything else.
- **Dependencies:** PAM auth/account/password callback ABI.
- **Integration role:** Fits modules used in login/policy/password-change flows without session lifecycle handling.
- **Risks:** Using this map for a module expected to manage sessions will hide required session entry points.
- **Study notes:** Common profile for credential/policy modules that do not open/close sessions.

## `sources/base-system/linux-pam/modules/maps/modules-auth-account-session.map`
- **Purpose:** Map for auth + account + session modules (no password-change hook).
- **Important symbols/config:** Exports `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt`, `pam_sm_open_session`, `pam_sm_close_session`.
- **Dependencies:** PAM ABI for authentication, credential establishment, account checks, and session lifecycle.
- **Integration role:** Suitable for login/session modules that validate and establish user environment but do not rotate passwords.
- **Risks:** Password update support is unavailable by design; misselection can cause `pam_chauthtok` path failures.
- **Study notes:** Bridges interactive login flow and session setup while excluding password management.

## `sources/base-system/linux-pam/modules/maps/modules-auth-account.map`
- **Purpose:** Map for modules implementing auth + account only.
- **Important symbols/config:** Exports `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt`; `local: *;` for all remaining symbols.
- **Dependencies:** PAM auth/account ABI only.
- **Integration role:** Used by modules that authenticate users and enforce account policy without session/password hooks.
- **Risks:** Session/password functionality is impossible through this ABI surface.
- **Study notes:** Minimal two-family profile; often used for policy + auth checks.

## `sources/base-system/linux-pam/modules/maps/modules-auth-session.map`
- **Purpose:** Map for auth + session modules (no account/password hooks).
- **Important symbols/config:** Exports `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_open_session`, `pam_sm_close_session`.
- **Dependencies:** PAM auth/session callback contract.
- **Integration role:** Supports authentication and session lifecycle orchestration while delegating account policy elsewhere.
- **Risks:** Account expiry/access checks won’t be provided by this module interface.
- **Study notes:** Useful in stacked PAM configs where account control is intentionally split into different modules.

## `sources/base-system/linux-pam/modules/maps/modules-auth.map`
- **Purpose:** Auth-only visibility map.
- **Important symbols/config:** Exports `pam_sm_authenticate` and `pam_sm_setcred` only.
- **Dependencies:** Core PAM authentication module ABI.
- **Integration role:** For modules that only verify identity and manage credentials.
- **Risks:** No account/session/password hooks; wrong map selection can make module appear “incomplete” in broader PAM flows.
- **Study notes:** Canonical minimal auth export set.

## `sources/base-system/linux-pam/modules/maps/modules-password.map`
- **Purpose:** Password-management-only map.
- **Important symbols/config:** Sole exported symbol is `pam_sm_chauthtok`.
- **Dependencies:** PAM password-change ABI.
- **Integration role:** Enables modules dedicated to credential update/rotation logic.
- **Risks:** Cannot participate in authentication or session handling; accidental use in auth stack will fail expectations.
- **Study notes:** Tightest specialization, ideal for isolated password backends.

## `sources/base-system/linux-pam/modules/maps/modules-session.map`
- **Purpose:** Session-only map.
- **Important symbols/config:** Exports `pam_sm_open_session` and `pam_sm_close_session`; hides all internals.
- **Dependencies:** PAM session lifecycle ABI.
- **Integration role:** For modules that create/tear down session state (logging, mounts, env setup/cleanup).
- **Risks:** No auth/account/password hooks; stack must provide those via other modules.
- **Study notes:** Clear separation-of-concerns profile for lifecycle-only behavior.

