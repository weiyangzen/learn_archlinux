# Research: sources/base-system/shadow/tests/chroot/login/01_login_sublogin/config_chroot/etc/pam.d/common-session-noninteractive

Source group: `group-004727-a3dc9c84d135`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `common-account` (`.../etc/pam.d/common-account`)
- **Purpose:** Shared PAM `account` policy for services that `@include` it; primarily account validity/expiry checks.
- **Important config/symbols:**  
  - `account [success=1 new_authtok_reqd=done default=ignore] pam_unix.so`  
  - `account requisite pam_deny.so` fallback hard-fail  
  - `account required pam_permit.so` ensures a success code exists in jump-style flow
- **Dependencies:** `pam_unix.so`, `pam_deny.so`, `pam_permit.so`; account data from `/etc/shadow`.
- **Integration role:** Central account gate reused by `login` and `other`; reduces per-service duplication.
- **Risks:** Control-flag jump logic is easy to misread; misplaced local module ordering could bypass intended checks.
- **Study notes:** Compare this with Debian/Ubuntu `pam-auth-update` generated stacks to understand why `pam_permit` appears after `pam_deny`.

### `common-auth` (`.../etc/pam.d/common-auth`)
- **Purpose:** Shared authentication stack (credential verification).
- **Important config/symbols:**  
  - `auth [success=1 default=ignore] pam_unix.so nullok_secure`  
  - `auth requisite pam_deny.so`  
  - `auth required pam_permit.so`
- **Dependencies:** `pam_unix.so` (local passwd/shadow auth), `pam_deny.so`, `pam_permit.so`.
- **Integration role:** Included by `login` and `other` as default auth backend.
- **Risks:** `nullok_secure` permits empty passwords under secure-terminal conditions; acceptable in tests but risky in production.
- **Study notes:** Verify which TTYs are considered “secure” in target distro to interpret `nullok_secure` behavior correctly.

### `common-password` (`.../etc/pam.d/common-password`)
- **Purpose:** Shared password-change policy.
- **Important config/symbols:**  
  - `password [success=1 default=ignore] pam_unix.so obscure sha512`  
  - `password requisite pam_deny.so`  
  - `password required pam_permit.so`
- **Dependencies:** `pam_unix.so` for password updates/hashing; underlying shadow utilities.
- **Integration role:** Included by `login` (and fallback `other`) for password-management path.
- **Risks:** `sha512` is legacy-but-common; modern environments may prefer yescrypt depending on libc/libxcrypt policy.
- **Study notes:** `obscure` enforces heuristic checks; review exact rules in `pam_unix` docs because they differ from strict password-quality modules (e.g., `pam_pwquality`).

### `common-session` (`.../etc/pam.d/common-session`)
- **Purpose:** Shared session open/close actions for interactive + non-interactive contexts.
- **Important config/symbols:**  
  - `session [default=1] pam_permit.so` jump priming  
  - `session requisite pam_deny.so` fallback deny  
  - `session required pam_permit.so`  
  - `session required pam_unix.so`
- **Dependencies:** `pam_unix.so`, `pam_permit.so`, `pam_deny.so`.
- **Integration role:** Baseline session chain included by `login` and `other`.
- **Risks:** Multiple `pam_permit` entries can obscure effective control flow for reviewers unfamiliar with PAM jumps.
- **Study notes:** Trace this with PAM control semantics table (`required/requisite` + bracketed actions) to confirm exact short-circuit behavior.

### `common-session-noninteractive` (`.../etc/pam.d/common-session-noninteractive`)
- **Purpose:** Session policy specifically for non-interactive services.
- **Important config/symbols:** Mirrors `common-session` with same `pam_permit`/`pam_deny`/`pam_unix` pattern.
- **Dependencies:** Same module set as `common-session`.
- **Integration role:** Intended include target for daemons/non-tty services (not directly referenced in shown `login` file).
- **Risks:** Drift risk if `common-session` and this file diverge over time; subtle service inconsistencies.
- **Study notes:** Check which service files include this variant vs `common-session` in the test chroot.

### `login` (`.../etc/pam.d/login`)
- **Purpose:** Full PAM policy for Shadow `login` service in chroot test setup.
- **Important config/symbols:**  
  - Anti-bruteforce delay: `pam_faildelay.so delay=3000000`  
  - Root tty restriction: `pam_securetty.so` with explicit control map  
  - Maintenance lockout: `pam_nologin.so`  
  - SELinux session close/open hooks (`pam_selinux.so`)  
  - Environment loading: `pam_env.so` from `/etc/environment` and `/etc/default/locale`  
  - Optional enrichment: `pam_group`, `pam_lastlog`, `pam_motd`, `pam_mail`, required `pam_limits`  
  - Core stack composition via `@include common-auth/account/session/password`
- **Dependencies:** PAM modules listed above; config files like `/etc/securetty`, `/etc/nologin`, `/etc/security/*`, locale/env files; SELinux module availability.
- **Integration role:** Primary entrypoint tying service-specific controls to shared `common-*` stacks.
- **Risks:**  
  - SELinux behavior differs if module absent/disabled (handled with `module_unknown=ignore`, but security posture changes).  
  - Inclusion of `common-password` in `login` is unusual for pure login path (harmless but worth verifying intent in tests).  
  - Optional modules may be missing in minimal chroot, changing runtime behavior/noise.
- **Study notes:** For test analysis, map module order to PAM phases (`auth/account/password/session`) and verify expected fail/pass paths for root/non-root and nologin scenarios.

### `other` (`.../etc/pam.d/other`)
- **Purpose:** PAM fallback for unspecified services.
- **Important config/symbols:** `@include common-auth`, `common-account`, `common-password`, `common-session`.
- **Dependencies:** Entire `common-*` suite and their module dependencies.
- **Integration role:** Prevents undefined service behavior by routing unknown service PAM calls through default policy.
- **Risks:** Broad fallback can unintentionally grant or deny capabilities for overlooked service names; auditing service-specific PAM files remains necessary.
- **Study notes:** In troubleshooting, remember missing `/etc/pam.d/<service>` often lands here, which can mask configuration omissions.

