# Research: sources/base-system/shadow/etc/login.access

Source group: `group-004426-ee90be5b1a27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/etc/Makefile.am`
- **Purpose:** Automake stub for installing/distributing `etc` config artifacts in the shadow source tree.
- **Important symbols/config:** `sysconf_DATA=login.defs`; `nonpam_files=limits login.access`; conditional `nonpam_DATA` installation under `if !USE_PAM`; `EXTRA_DIST` ensures these files are shipped in tarballs; `SUBDIRS = pam.d shadow-maint`.
- **Dependencies:** GNU Automake variables/conditionals and top-level configure-time `USE_PAM` feature toggle.
- **Integration role:** Controls whether non-PAM policy files are installed to `/etc` and ensures baseline config files are included in `make dist`.
- **Risks:** PAM/non-PAM mismatch can silently skip installing `limits`/`login.access`; empty `default_DATA` suggests placeholder behavior that downstream packagers may override.
- **Study notes:** Confirm where `USE_PAM` is defined and how distro packaging overrides install destinations (`sysconfdir`).

### `sources/base-system/shadow/etc/limits`
- **Purpose:** Documentation/template for `/etc/limits` resource-limit entries.
- **Important symbols/config:** Syntax is `<username> <limits-string>`; wildcard user `*`; flags like `N` (open files), `U` (process count), `T` (CPU minutes), etc.; sample entries are commented.
- **Dependencies:** Parsed by shadow/login limit handling (historically non-PAM path); semantics tied to `limits(5)`.
- **Integration role:** Acts as distributable default/example for non-PAM setups; no active limits are enforced from this file as shown.
- **Risks:** If admins uncomment aggressive values, can cause login failures or constrained sessions; several comments are legacy/kernel-version specific and easy to misread.
- **Study notes:** Compare with PAM-based `limits.conf` usage in modern systems to avoid duplicated/conflicting policy.

### `sources/base-system/shadow/etc/login.access`
- **Purpose:** Template and rule grammar reference for login access control (`permission:users:origins`).
- **Important symbols/config:** First-match-wins rule scan; `+`/`-` permission; supports `ALL`, `LOCAL`, netgroups (`@group`), and `EXCEPT`; group matching excludes implicit primary-group lookup.
- **Dependencies:** Consumed by access-control logic in login stack (or PAM-equivalent policy paths when PAM is enabled).
- **Integration role:** Ships policy examples for host/tty-based login allow/deny controls in non-PAM-oriented deployments.
- **Risks:** Ordering mistakes can unintentionally lock out legitimate users or over-broaden access; example rules are commented, so effective policy may be “no explicit restrictions.”
- **Study notes:** Validate actual runtime path (shadow login vs PAM modules) before assuming this file is authoritative.

### `sources/base-system/shadow/etc/login.defs`
- **Purpose:** Central default configuration for shadow utilities and login/account behavior.
- **Important symbols/config:** Active defaults include `FAIL_DELAY 3`, `UMASK 022`, `PASS_MAX_DAYS 99999`, `UID_MIN 1000`, `GID_MIN 1000`, `LOGIN_RETRIES 5`, `PREVENT_NO_AUTH superuser`, `ENV_PATH`/`ENV_SUPATH`, `TTYGROUP tty`, `TTYPERM 0600`, plus many commented optional hardening/perf knobs.
- **Dependencies:** Read by multiple shadow tools (`login`, `su`, `useradd`, `groupadd`, password tooling). Several options explicitly depend on PAM state or compile-time features (encryption method support).
- **Integration role:** Defines packaged baseline security/usability defaults and account-ID allocation ranges; also documents optional subordinate ID deterministic modes and wrap-risk toggles.
- **Risks:** Inconsistency with PAM configs can negate expectations (e.g., auth delays, hash method); permissive/default values (`DEFAULT_HOME yes`, long password max age) may conflict with hardened policy; dangerous wrap options for deterministic subids are documented but must remain disabled.
- **Study notes:** Map which keys are actually consumed in this shadow version/build; audit against distro security baseline and PAM stack to identify dead or conflicting settings.

