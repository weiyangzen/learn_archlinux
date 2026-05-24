# Research: sources/base-system/linux-pam/libpam/include/security/_pam_compat.h

Source group: `group-003704-7ea9e105713e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/libpam/include/security/_pam_compat.h`
- **Purpose:** Compatibility shim for ABI/API constant differences, mainly Solaris vs Linux-PAM values.
- **Important symbols/config:**
  - Solaris remaps for `PAM_PRELIM_CHECK`, `PAM_UPDATE_AUTHTOK`.
  - Solaris remaps for many return codes (`PAM_AUTH_ERR`, `PAM_USER_UNKNOWN`, etc.) and flags (`PAM_SILENT`, `PAM_ESTABLISH_CRED`, etc.).
  - Non-Solaris alias: `PAM_AUTHTOK_RECOVER_ERR -> PAM_AUTHTOK_RECOVERY_ERR`.
- **Dependencies:** Behavior gated by preprocessor macros:
  - platform: `solaris` or `__SVR4 && sun`
  - include-order markers: `_SECURITY_PAM_MODULES_H`, `_SECURITY__PAM_TYPES_H`.
- **Integration role:** Included by public headers (`pam_appl.h`, `pam_modules.h`) to normalize constants for consumers compiling on divergent PAM ecosystems.
- **Risks:** Heavy `#undef/#define` constant rewriting can hide mismatches; include-order-dependent behavior can be subtle.
- **Study notes:** This file exists for binary/source portability, not new functionality.

### `sources/base-system/linux-pam/libpam/include/security/_pam_macros.h`
- **Purpose:** Internal/shared utility macros for memory handling and optional debug logging helpers.
- **Important symbols/config:**
  - `x_strdup(s)` null-safe `strdup`.
  - `_pam_drop`, `_pam_drop_reply` cleanup helpers.
  - Deprecated overwrite helpers: `_pam_overwrite`, `_pam_overwrite_n` (explicitly warned as unreliable).
  - Debug path under `PAM_DEBUG`: `D(x)`, `_pam_output_debug[_info]`, `_pam_show_mem`, `_pam_show_reply`.
  - Log target: `_PAM_LOGFILE` default `/var/run/pam-debug.log`.
- **Dependencies:** `_pam_types.h` (for attributes/macros), libc headers, file/syscall APIs when debug enabled.
- **Integration role:** Shared macro layer used across libpam/module code for legacy idioms and debug instrumentation.
- **Risks:** 
  - “Secure erase” macros are not reliable (compiler optimization risk).
  - Debug logging may leak sensitive material if enabled in production.
  - `_pam_show_reply` appears to print `resp_retcode` via `_retcode` token mismatch in macro text (possible bug/confusion point).
- **Study notes:** Treat overwrite macros as historical; prefer modern explicit zeroization primitives in new code.

### `sources/base-system/linux-pam/libpam/include/security/_pam_types.h`
- **Purpose:** Core public type/constant contract shared by PAM apps and PAM modules.
- **Important symbols/config:**
  - Opaque `pam_handle_t`.
  - Version macros: `__LINUX_PAM__`, `__LINUX_PAM_MINOR__`.
  - Return codes (`PAM_SUCCESS`..`PAM_INCOMPLETE`) and `_PAM_RETURN_VALUES`.
  - Flags (`PAM_SILENT`, `PAM_ESTABLISH_CRED`, etc.), item keys (`PAM_USER`, `PAM_AUTHTOK`, ...).
  - GCC attribute abstraction macros: `PAM_FORMAT`, `PAM_DEPRECATED`, `PAM_NONNULL`.
  - Core API declarations: `pam_set_item`, `pam_get_item`, `pam_putenv`, `pam_fail_delay`, etc.
  - Conversation and auth structs: `pam_message`, `pam_response`, `pam_conv`, `pam_xauth_data`.
- **Dependencies:** C compiler feature detection (`__GNUC__`), used by nearly all other security headers.
- **Integration role:** Foundational ABI/header for both application-facing (`pam_appl.h`) and module-facing (`pam_modules.h`, `pam_ext.h`, `pam_modutil.h`) layers.
- **Risks:** Numeric constants are ABI-critical; drift or platform remapping errors can break module/app interoperability.
- **Study notes:** This is the primary “vocabulary” header; all higher-level headers layer on top of it.

### `sources/base-system/linux-pam/libpam/include/security/meson.build`
- **Purpose:** Meson install manifest for public PAM headers in this directory.
- **Important symbols/config:** `install_headers([...], install_dir: includedir)` for `_pam_*` and `pam_*` headers.
- **Dependencies:** Meson build system variables (`includedir`).
- **Integration role:** Controls what headers are exported to system include path during build/install.
- **Risks:** Omitting/adding headers here directly changes SDK surface available to downstream builds.
- **Study notes:** Useful for mapping intended public interface boundary.

### `sources/base-system/linux-pam/libpam/include/security/pam_appl.h`
- **Purpose:** Public application API for interacting with PAM transaction lifecycle.
- **Important symbols/config:**
  - Entry/exit: `pam_start`, `pam_start_confdir`, `pam_end`.
  - Auth/account/session/password ops: `pam_authenticate`, `pam_setcred`, `pam_acct_mgmt`, `pam_open_session`, `pam_close_session`, `pam_chauthtok`.
  - Includes `_pam_compat.h` for cross-platform constant adjustments.
- **Dependencies:** `_pam_types.h`; optional C++ linkage guards.
- **Integration role:** Main include for PAM-aware applications.
- **Risks:** Consumers must pass correct flags/flow; compatibility remaps can change numeric expectations on non-Linux targets.
- **Study notes:** `pam_start_confdir` is notable non-minimal API extension for custom config directory selection.

### `sources/base-system/linux-pam/libpam/include/security/pam_ext.h`
- **Purpose:** Linux-PAM-specific extension API for module developers (non-portable conveniences).
- **Important symbols/config:**
  - Logging helpers: `pam_vsyslog`, `pam_syslog`.
  - User interaction helpers: `pam_vprompt`, `pam_prompt`, and macros `pam_error`, `pam_info` (+ `v*` variants).
  - Auth token helpers: `pam_get_authtok`, `_noverify`, `_verify`.
- **Dependencies:** `_pam_types.h`, `stdarg.h`, `PAM_FORMAT`/`PAM_NONNULL` attributes.
- **Integration role:** Reduces boilerplate in modules for prompt/log/token retrieval.
- **Risks:** Explicitly non-standard; code depending on this header is less portable across PAM implementations.
- **Study notes:** The variadic format attributes improve compile-time format-string checks.

### `sources/base-system/linux-pam/libpam/include/security/pam_modules.h`
- **Purpose:** Public module-side API and required service-module entrypoint signatures.
- **Important symbols/config:**
  - Module data APIs: `pam_set_data`, `pam_get_data`, `pam_get_user`.
  - Service module hooks: `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt`, `pam_sm_open_session`, `pam_sm_close_session`, `pam_sm_chauthtok`.
  - Module-only chauthtok flags: `PAM_PRELIM_CHECK`, `PAM_UPDATE_AUTHTOK`.
  - `PAM_DATA_REPLACE`, legacy `PAM_EXTERN`.
  - Includes `_pam_compat.h`.
- **Dependencies:** `_pam_types.h`; C++ extern guards.
- **Integration role:** Contract every PAM module must implement/use to integrate with libpam dispatcher.
- **Risks:** Hook signatures and return codes are strict ABI; mistakes cause module load/runtime failures.
- **Study notes:** The two chauthtok flags are explicitly module-interface-only, not for applications.

### `sources/base-system/linux-pam/libpam/include/security/pam_modutil.h`
- **Purpose:** Utility wrapper API for PAM modules (thread-safer lookups, group/user checks, privilege handling, fd sanitization, key-value lookup).
- **Important symbols/config:**
  - NSS-style wrappers: `pam_modutil_getpwnam/getpwuid/getgrnam/getgrgid/getspnam`.
  - Membership checks: `pam_modutil_user_in_group_*`.
  - IO helpers: `pam_modutil_read/write`.
  - Audit helper: `pam_modutil_audit_write`.
  - Privilege state struct `pam_modutil_privs`, macro `PAM_MODUTIL_DEF_PRIVS`, drop/regain funcs.
  - Helper-fd sanitizer with `enum pam_modutil_redirect_fd`.
  - Config lookup: `pam_modutil_search_key`.
- **Dependencies:** system account headers (`pwd.h`, `grp.h`, `shadow.h`), `_pam_types.h`.
- **Integration role:** Reusable support library surface for modules to avoid ad-hoc unsafe libc/syscall patterns.
- **Risks:** Privilege drop/regain misuse can create security bugs; shadow/group APIs vary by platform capabilities.
- **Study notes:** Header comment notes internal `pam_[sg]et_data` usage with `pam_modutil_*` prefixes, implying per-`pamh` cached state patterns.

