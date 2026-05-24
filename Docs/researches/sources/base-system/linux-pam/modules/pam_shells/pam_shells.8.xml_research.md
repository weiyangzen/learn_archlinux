# Research: sources/base-system/linux-pam/modules/pam_shells/pam_shells.8.xml

Source group: `group-003750-0b613e7d6386`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/linux-pam/modules/pam_shells/README.xml`
- **Purpose:** DocBook article wrapper for module documentation; it assembles `README.html`/`pam_shells.txt` content by XIncluding sections from `pam_shells.8.xml`.
- **Important symbols/config:** Uses XInclude `xpointer(id("...")/*)` to pull specific manpage sections (`name`, `description`, `options`, `examples`, `author`).
- **Dependencies:** Requires XML toolchain support for XInclude (validated/transformed by Meson targets in this directory).
- **Integration role:** Keeps module README derived from manpage source, reducing doc drift between installed man page and module text docs.
- **Risks:** If IDs in `pam_shells.8.xml` change, includes break silently at authoring time unless caught by build validation.
- **Study notes:** This file intentionally omits some manpage sections (for example return values), so README scope is curated, not full parity.

## FILE: `sources/base-system/linux-pam/modules/pam_shells/meson.build`
- **Purpose:** Shared per-module build script used in each module directory; builds PAM shared module, manpages, README text docs, optional helpers/config, and tests.
- **Important symbols/config:**
- `module = fs.name(meson.current_source_dir())` drives all conditional behavior by directory name.
- For `pam_shells`, `pam_module_deps += [libeconf]` is the key branch.
- Exports are constrained via `module.map` using linker `--version-script`.
- README pipeline: `README.xml -> README.html` via `xsltproc`, then HTML-to-text converter (`redir_exe`, `browser`) to install docs.
- Test wiring includes generic `dlopen` test and optional retval tests if `tst-<module>-retval.c` exists.
- **Dependencies:** Meson, libpam internal/public deps, XML tools (`xmllint`, `xsltproc`, stylesheets), and module-specific libs (for this module: `libeconf`).
- **Integration role:** Central build contract for Linux-PAM modules; `pam_shells` participates by naming convention with minimal module-specific overrides.
- **Risks:**
- Heavy conditional logic means feature toggles/library detection can change outputs across distros.
- Documentation build depends on host XML tooling and stylesheets; packaging/build reproducibility can fail outside expected environment.
- **Study notes:** Even though file is in `pam_shells/`, most logic is cross-module infrastructure; for this module, the meaningful deltas are `libeconf`, `module.map`, docs, and generic test hook.

## FILE: `sources/base-system/linux-pam/modules/pam_shells/module.map`
- **Purpose:** Linker version script restricting exported symbols from `pam_shells.so`.
- **Important symbols/config:** Exports only `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_acct_mgmt`; marks everything else local.
- **Dependencies:** Consumed by linker flags from `meson.build`.
- **Integration role:** Enforces PAM module ABI surface expected by PAM dispatcher while hiding internals.
- **Risks:** Missing required PAM entrypoints would cause runtime load/use failures; extra exports are prevented by design.
- **Study notes:** Matches implementation in `pam_shells.c` exactly, indicating tight ABI discipline.

## FILE: `sources/base-system/linux-pam/modules/pam_shells/pam_shells.8.xml`
- **Purpose:** Canonical DocBook manpage source for `pam_shells(8)`.
- **Important symbols/config:**
- Declares module behavior: allow access only when user shell is listed as valid.
- Documents vendor/econf fallback file search order when `/etc/shells` is absent (conditional paragraph).
- States provided PAM types: `auth` and `account`.
- Return codes documented: `PAM_AUTH_ERR`, `PAM_SUCCESS`, `PAM_USER_UNKNOWN`, `PAM_SERVICE_ERR`.
- **Dependencies:** DocBook toolchain; `%vendordir%` and profile-condition substitutions during build.
- **Integration role:** Source of truth for installed manpage and sections reused by `README.xml`.
- **Risks:** Doc conditional text can diverge from compile-time feature flags if build/profile parameters are inconsistent.
- **Study notes:** Options section explicitly says no options; stack behavior is controlled entirely by placement/control flags in PAM config.

## FILE: `sources/base-system/linux-pam/modules/pam_shells/pam_shells.c`
- **Purpose:** Security gate PAM module validating that a user’s login shell is in trusted shell lists.
- **Important symbols/config:**
- Constants: `SHELL_FILE` (`/etc/shells`), `DEFAULT_SHELL` (`/bin/sh`), and econf names (`SHELLS`, `ETCDIR`).
- `check_file()`: rejects missing, world-writable, or non-regular files.
- `perform_check()`: shared logic for both auth/account paths.
- Uses `pam_get_user` and `pam_modutil_getpwnam` to resolve user and shell.
- Empty shell string falls back to `/bin/sh`; `NULL` shell returns `PAM_AUTH_ERR`.
- Two parsing modes:
- With `USE_ECONF && VENDORDIR`: reads merged shell entries through `pam_econf_readconfig` + `econf_getKeys`.
- Without econf: reads `/etc/shells` line-by-line, accepting only entries beginning with `/`.
- Entry points: `pam_sm_authenticate`, `pam_sm_acct_mgmt` call `perform_check`; `pam_sm_setcred` always succeeds.
- **Dependencies:** PAM APIs (`pam_modules`, `pam_modutil`, `pam_ext`), libc/syscalls, optional `pam_econf`/`libeconf`.
- **Integration role:** Loadable PAM module (`pam_shells.so`) inserted into service stacks to deny non-approved shells early.
- **Risks:**
- Deny-by-default on parse/stat errors can lock out users during config/file-permission mistakes.
- Behavior differs between econf and legacy parsing paths; deployment expectations must match build flags.
- `NULL` shell handling is stricter than empty-string handling (explicit TODO comment), which may surprise operators.
- **Study notes:** Security posture prioritizes file integrity and conservative failure; logging is via `pam_syslog` with useful operational messages.

## FILE: `sources/base-system/linux-pam/modules/pam_shells/tst-pam_shells`
- **Purpose:** Minimal shell test wrapper that verifies module loadability via shared `tst-dlopen`.
- **Important symbols/config:** Executes `../../tests/tst-dlopen .libs/pam_shells.so`.
- **Dependencies:** POSIX shell, built module in `.libs`, shared test helper script/binary.
- **Integration role:** Smoke test in module test suite ensuring built artifact can be dynamically loaded.
- **Risks:** Only tests `dlopen`; does not validate shell-check semantics or return-code behavior.
- **Study notes:** Functional behavior testing would need additional PAM conversation/user fixture tests beyond this loader check.

