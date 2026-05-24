# Research: sources/base-system/linux-pam/modules/pam_localuser/tst-pam_localuser-retval.c

Source group: `group-003735-9f858f2c412b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/linux-pam/modules/pam_localuser/README.xml`
- **Purpose:** DocBook wrapper that assembles module README content from `pam_localuser.8.xml` via XInclude.
- **Important symbols/config:** XPointer IDs used: `pam_localuser-name`, `-description`, `-options`, `-examples`, `-author`.
- **Dependencies:** Depends on the manpage XML structure and those exact XML IDs remaining stable.
- **Integration role:** Build system transforms this into HTML/TXT docs; avoids duplicating documentation text.
- **Risks:** If IDs in `pam_localuser.8.xml` change, README generation silently loses sections or fails validation.
- **Study notes:** This file is composition-only; authoritative prose lives in `pam_localuser.8.xml`.

### FILE: `sources/base-system/linux-pam/modules/pam_localuser/meson.build`
- **Purpose:** Generic per-module Meson recipe used in each PAM module directory; here it builds/installs `pam_localuser`.
- **Important symbols/config:** `module = fs.name(meson.current_source_dir())`; `pam_module_src` defaults to `[module + '.c']`; version script via `module.map`; man/README generation via `xsltproc`; tests `dlopen <module>` and optional `tst-<module>-retval`.
- **Dependencies:** Core deps for this module path are `libpam_internal_dep` and `libpam_dep`; doc tools (`xmllint`, `xsltproc`); linker version-script support.
- **Integration role:** Produces `pam_localuser.so`, installs man/docs, and wires tests. Most conditional branches target other modules and do not apply to `pam_localuser`.
- **Risks:** Centralized shared build logic means broad edits can regress many modules; doc build relies on XML validity/toolchain availability.
- **Study notes:** For `pam_localuser`, behavior is mostly “default path + tests”; no extra helper binaries/config files installed.

### FILE: `sources/base-system/linux-pam/modules/pam_localuser/module.map`
- **Purpose:** Linker version script controlling exported symbols from the shared module.
- **Important symbols/config:** Exports PAM service hooks: `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt`, `pam_sm_open_session`, `pam_sm_close_session`, `pam_sm_chauthtok`; hides all others (`local: *;`).
- **Dependencies:** Consumed by Meson `shared_module(... link_args: -Wl,--version-script=...)`.
- **Integration role:** Ensures only PAM entry points are externally visible.
- **Risks:** Export list must match implemented API expectations; missing export breaks module invocation.
- **Study notes:** Export set is broader than functional core, aligning with “all module types provided” docs.

### FILE: `sources/base-system/linux-pam/modules/pam_localuser/pam_localuser.8.xml`
- **Purpose:** Canonical module manpage (DocBook) describing behavior, options, return codes, examples, and references.
- **Important symbols/config:** Options `debug` and `file=/path/passwd`; states all PAM module types are provided; return values include `PAM_SUCCESS`, `PAM_SERVICE_ERR`, `PAM_PERM_DENIED`, etc.
- **Dependencies:** Referenced by `README.xml` via XInclude and transformed into installed man pages during build.
- **Integration role:** User/admin-facing contract for configuring `pam_localuser.so` in PAM stacks.
- **Risks:** Text drift vs implementation (e.g., nuances of how usernames are parsed/validated) can mislead operators.
- **Study notes:** Example policy combines `pam_localuser` with `pam_wheel` to constrain `su` access.

### FILE: `sources/base-system/linux-pam/modules/pam_localuser/pam_localuser.c`
- **Purpose:** Implements membership check against passwd-style user database for PAM transactions.
- **Important symbols/config:** Core helper `pam_localuser(...)`; option parse supports `debug` and `file=`; user retrieval via `pam_get_user`; verification via `pam_modutil_check_user_in_passwd`.
- **Dependencies:** PAM APIs (`pam_modules.h`, `pam_ext.h`), PAM utility (`pam_modutil.h`), syslog logging.
- **Integration role:** All major PAM hooks except `setcred` delegate to the same check; `pam_sm_setcred` always returns `PAM_SUCCESS`.
- **Risks:** Unknown options only log errors and do not fail closed; semantics rely heavily on `pam_modutil_check_user_in_passwd` behavior and passwd-file formatting.
- **Study notes:** Two-pass argv scan: first toggles debug, second handles options and logging; maps `PAM_CONV_AGAIN` to `PAM_INCOMPLETE`.

### FILE: `sources/base-system/linux-pam/modules/pam_localuser/tst-pam_localuser`
- **Purpose:** Minimal shell smoke test to verify module can be dynamically loaded.
- **Important symbols/config:** Calls shared test harness `../../tests/tst-dlopen` with `.libs/pam_localuser.so`.
- **Dependencies:** Build artifacts in `.libs`, shared `tst-dlopen` script.
- **Integration role:** Fast sanity check in module test workflow.
- **Risks:** Only tests loadability, not functional authorization semantics.
- **Study notes:** Complements richer C return-value test.

### FILE: `sources/base-system/linux-pam/modules/pam_localuser/tst-pam_localuser-retval.c`
- **Purpose:** Functional test validating `pam_localuser` return codes across default, missing, and custom passwd-file scenarios.
- **Important symbols/config:** Uses `pam_start_confdir` with generated service file; constants `service_file`, `passwd_file`, `missing_file`; crafted account lines (`alice`, `bob`, synthetic long `craig`-pattern case).
- **Dependencies:** PAM application API (`security/pam_appl.h`), project test macros (`test_assert.h`), runtime availability of built module via `LTDIR`.
- **Integration role:** Confirms expected outcomes (`PAM_SERVICE_ERR`, `PAM_PERM_DENIED`, `PAM_SUCCESS`) and guards parser/lookup edge behavior.
- **Risks:** Focused on `auth` path via `pam_authenticate`; does not directly exercise account/session/password hooks even though code shares helper.
- **Study notes:** Test cases explicitly check rejection of malformed-like usernames (`root:x`, `alice:x`) and non-listed user (`craig`) despite crafted passwd content.

