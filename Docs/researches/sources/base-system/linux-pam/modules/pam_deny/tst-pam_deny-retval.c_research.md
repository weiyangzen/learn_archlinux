# Research: sources/base-system/linux-pam/modules/pam_deny/tst-pam_deny-retval.c

Source group: `group-003720-8984050ae58b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/modules/pam_deny/README.xml`
- **Purpose:** DocBook wrapper for module README content; it assembles selected sections from `pam_deny.8.xml` via XInclude.
- **Important symbols/configuration:** Uses `xi:include` with `xpointer(id(...))` targets: `pam_deny-name`, `pam_deny-description`, `pam_deny-examples`, `pam_deny-author`.
- **Dependencies:** DocBook 5.0 namespace, XInclude-capable XML tooling (`xmllint`/`xsltproc` in build).
- **Integration role:** Feeds Meson doc pipeline that generates `README.html` then installs a textified module doc.
- **Risks:** Tight coupling to IDs in `pam_deny.8.xml`; ID rename/removal breaks includes silently at authoring time or hard-fails in validation.
- **Study notes:** This file is intentionally minimal; canonical content lives in the manpage XML.

### `sources/base-system/linux-pam/modules/pam_deny/meson.build`
- **Purpose:** Shared per-module Meson recipe used by many PAM modules, including `pam_deny`, for build, manpages, docs, install artifacts, and tests.
- **Important symbols/configuration:**  
  - `module = fs.name(meson.current_source_dir())` drives conditional branches.  
  - For `pam_deny`, effective core is `pam_module_src = ['pam_deny.c']`, deps `[libpam_internal_dep, libpam_dep]`, version script `module.map`.  
  - Exports controlled by `-Wl,--version-script=...`.  
  - Doc targets: `README.xml -> README.html -> module.txt`.  
  - Generic tests: `test('dlopen ' + module, tst_dlopen, args: [pam_module])`; optional retval test auto-enabled if `tst-<module>-retval.c` exists.
- **Dependencies:** Meson, toolchain/linker, XML toolchain (`xmllint`, `xsltproc`), numerous optional libs for other modules (SELinux, audit, crypto, etc.).
- **Integration role:** Centralized module build contract; `pam_deny` inherits the same packaging/testing/doc behavior as other modules.
- **Risks:**  
  - High conditional complexity can cause accidental regressions across modules.  
  - Docs/test generation depends on external tools and build-time variables (`LTDIR`, stylesheets, validators).  
  - Per-module behavior is implicit; understanding `pam_deny` requires mentally filtering many unrelated branches.
- **Study notes:** Treat this as infrastructure; isolate the `module == 'pam_deny'` path plus generic sections (`shared_module`, docs, tests).

### `sources/base-system/linux-pam/modules/pam_deny/module.map`
- **Purpose:** Linker version-script defining exported PAM service entrypoints and hiding everything else.
- **Important symbols/configuration:** Exports only `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt`, `pam_sm_chauthtok`, `pam_sm_open_session`, `pam_sm_close_session`; `local: *;` hides all remaining symbols.
- **Dependencies:** GNU ld-style `--version-script` support (or compatible linker behavior).
- **Integration role:** Enforces stable module ABI surface expected by PAM loader.
- **Risks:** Missing or mismatched symbol names would make module load succeed/fail unpredictably at runtime depending on call path.
- **Study notes:** Confirms module implements all four PAM management groups.

### `sources/base-system/linux-pam/modules/pam_deny/pam_deny.8.xml`
- **Purpose:** Authoritative manual page for `pam_deny` behavior and usage.
- **Important symbols/configuration:**  
  - Declares no options.  
  - States all module types are provided.  
  - Documents fixed return codes per function class: auth/account `PAM_AUTH_ERR`, setcred `PAM_CRED_ERR`, password `PAM_AUTHTOK_ERR`, session `PAM_SESSION_ERR`.  
  - Includes “OTHER” fallback example using `pam_warn` + `pam_deny`.
- **Dependencies:** DocBook toolchain for rendering.
- **Integration role:** Source for both installed manpage and README fragments via `README.xml` XInclude.
- **Risks:** Example-driven misconfiguration risk: using `pam_deny` in wrong control position can lock out legitimate access.
- **Study notes:** Behavior is intentionally deterministic; this is a policy primitive for default-deny stacks.

### `sources/base-system/linux-pam/modules/pam_deny/pam_deny.c`
- **Purpose:** Implementation of a “hard deny” PAM module.
- **Important symbols/configuration:** Defines all six PAM service hooks, each ignoring inputs and returning a fixed failure code.
- **Dependencies:** `config.h`, `security/pam_modules.h`, PAM ABI entrypoint names matching `module.map`.
- **Integration role:** Runtime enforcement module used in PAM stack rules to guarantee failure for selected flows (commonly `other` fallback).
- **Risks:**  
  - Any stack path reaching this module fails by design; ordering/control-flag mistakes can cause total auth outage.  
  - No logging in-module; diagnosis relies on surrounding modules/app logs.
- **Study notes:** Extremely small and auditable; ideal for verifying PAM control semantics in tests.

### `sources/base-system/linux-pam/modules/pam_deny/tst-pam_deny`
- **Purpose:** Shell smoke test invoking shared `tst-dlopen` helper on built `pam_deny.so`.
- **Important symbols/configuration:** Calls `../../tests/tst-dlopen .libs/pam_deny.so`.
- **Dependencies:** POSIX shell, helper script/binary at relative path, libtool-style `.libs` layout.
- **Integration role:** Legacy/simple module-load sanity check.
- **Risks:** Relative paths and `.libs` assumption are build-layout-sensitive; may be brittle outside expected harness.
- **Study notes:** Meson also has native `dlopen` test wiring; this script appears supplemental/legacy.

### `sources/base-system/linux-pam/modules/pam_deny/tst-pam_deny-retval.c`
- **Purpose:** Verifies each PAM API call returns documented `pam_deny` error codes.
- **Important symbols/configuration:**  
  - Builds temporary service file `tst-pam_deny-retval.service` pointing to module `.so` via `cwd` + `LTDIR`.  
  - Uses `pam_start_confdir(..., ".", &pamh)` to load local service config.  
  - Asserts exact return values for `pam_authenticate`, `pam_setcred`, `pam_acct_mgmt`, `pam_chauthtok`, `pam_open_session`, `pam_close_session`.
- **Dependencies:** PAM application API (`pam_appl.h`), test assertion framework (`test_assert.h`), libc filesystem/process calls.
- **Integration role:** Behavioral contract test backing docs + implementation consistency.
- **Risks:**  
  - Relies on build macros/env (`LTDIR`) and writable cwd.  
  - Empty username (`""`) is intentional here but could mask behavior differences unrelated to module return mapping.
- **Study notes:** Strong regression guard: if any function return code changes, test fails immediately.

