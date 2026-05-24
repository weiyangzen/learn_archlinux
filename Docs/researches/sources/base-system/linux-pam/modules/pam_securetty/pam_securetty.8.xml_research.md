# Research: sources/base-system/linux-pam/modules/pam_securetty/pam_securetty.8.xml

Source group: `group-003746-fd8be6e1a00c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/linux-pam/modules/pam_securetty/README.xml`
- **Purpose**: DocBook wrapper that builds module README content by XIncluding selected sections from `pam_securetty.8.xml`.
- **Important symbols/config**: `xi:include` with `xpointer(id(...))` pulls `name`, `description`, `options`, `examples`, and `author`.
- **Dependencies**: Depends on the manpage XML structure and stable XML IDs in `pam_securetty.8.xml`.
- **Integration role**: Feeds Meson doc pipeline (`README.xml` -> `README.html` -> `pam_securetty.txt` install artifact).
- **Risks**: If referenced IDs change or are removed, README generation breaks or becomes incomplete.
- **Study notes**: This file is intentionally thin; the real documentation source of truth is `pam_securetty.8.xml`.

## `sources/base-system/linux-pam/modules/pam_securetty/meson.build`
- **Purpose**: Generic per-module build script used across PAM module directories; behavior is keyed by `module = fs.name(meson.current_source_dir())`.
- **Important symbols/config**:
  - Builds shared module with `shared_module(...)`, no name prefix, installed to `securedir`.
  - For `pam_securetty`, effective defaults are:
    - `pam_module_src = ['pam_securetty.c']`
    - `pam_module_deps = [libpam_internal_dep, libpam_dep]`
    - version script: `module.map` via `-Wl,--version-script=...`
  - Man/doc build:
    - validates XML via `xmllint` + DocBook RNG
    - renders manpage via `xsltproc`
    - renders README text from `README.xml`
  - Tests:
    - always runs `test('dlopen ' + module, ...)`
    - optional retval test only if `tst-pam_securetty-retval.c` exists (not shown here)
- **Dependencies**: Meson, PAM internal/public libs, XML toolchain (`xmllint`, `xsltproc`), shared stylesheets/params from parent build.
- **Integration role**: Connects source, symbol export policy, docs, install paths, and smoke tests into distro/package build flow.
- **Risks**: Broad conditional logic is shared across modules; accidental edits can affect many modules, not just `pam_securetty`.
- **Study notes**: For this module, ignore most `if module == ...` branches; they are template logic for other PAM modules.

## `sources/base-system/linux-pam/modules/pam_securetty/module.map`
- **Purpose**: Linker version script controlling exported symbols from `pam_securetty.so`.
- **Important symbols/config**:
  - `global`: `pam_sm_acct_mgmt`, `pam_sm_authenticate`, `pam_sm_setcred`
  - `local: *;` hides everything else
- **Dependencies**: Consumed by linker via Meson `link_args`.
- **Integration role**: Enforces PAM plugin ABI surface and minimizes accidental symbol leakage.
- **Risks**: Missing required PAM entry points would break module loading; over-exporting would weaken ABI hygiene.
- **Study notes**: Exports both `auth` and `acct` handlers even though docs emphasize auth use.

## `sources/base-system/linux-pam/modules/pam_securetty/pam_securetty.8.xml`
- **Purpose**: Canonical manpage for module behavior, options, return codes, and usage.
- **Important symbols/config**:
  - Module purpose: restrict root login to “secure” TTYs.
  - Options: `debug`, `noconsole`.
  - Behavior notes:
    - checks `/etc/securetty`; if missing, can use `%vendordir%/securetty` when built with vendordir support.
    - rejects insecure securetty files (world-writable or non-regular file).
    - may allow kernel console and active console TTYs unless `noconsole`.
  - Declares return values (`PAM_SUCCESS`, `PAM_AUTH_ERR`, `PAM_SERVICE_ERR`, etc.).
- **Dependencies**: DocBook toolchain; references `securetty(5)`, PAM config manpages.
- **Integration role**: User/admin-facing contract for expected runtime semantics.
- **Risks**: Any drift from `pam_securetty.c` behavior creates operator confusion.
- **Study notes**: Explicitly warns it depends on application correctly setting `PAM_TTY`.

## `sources/base-system/linux-pam/modules/pam_securetty/pam_securetty.c`
- **Purpose**: Implements root TTY restriction logic for PAM auth/account hooks.
- **Important symbols/config**:
  - Option flags: `PAM_DEBUG_ARG`, `PAM_NOCONSOLE_ARG`.
  - Key paths: `SECURETTY_FILE` (`/etc/securetty`), optional `SECURETTY2_FILE` (`VENDORDIR/securetty`), `/proc/cmdline`, `/sys/class/tty/console/active`.
  - Core functions:
    - `_pam_parse(...)` parses `debug`/`noconsole`.
    - `securetty_perform_check(...)` executes policy.
    - `pam_sm_authenticate(...)` and `pam_sm_acct_mgmt(...)` both call common check.
    - `pam_sm_setcred(...)` returns `PAM_SUCCESS`.
- **Dependencies**:
  - PAM APIs: `pam_get_user`, `pam_get_item(PAM_TTY)`, `pam_modutil_getpwnam`, logging helpers.
  - C/POSIX I/O and stat checks (`stat`, `fopen`, `getline`).
- **Integration role**:
  - Non-root users bypass (`PAM_SUCCESS`).
  - Root requires matching TTY in securetty file, or console allowances (unless `noconsole`).
  - Unknown user returns `PAM_USER_UNKNOWN` when access denied path is hit.
- **Risks**:
  - If `/etc/securetty` (and vendor fallback) cannot be opened, code returns success for compatibility; this is permissive by design.
  - Security depends on trusted `PAM_TTY` from caller application.
  - Console auto-allow can widen access unless admins set `noconsole`.
- **Study notes**:
  - Normalizes `/dev/` prefix and supports numeric tty as `pts/<n>` convenience.
  - Explicit file-integrity check (`!S_ISREG` or world-writable) is a critical guardrail.

## `sources/base-system/linux-pam/modules/pam_securetty/tst-pam_securetty`
- **Purpose**: Minimal shell smoke test wrapper.
- **Important symbols/config**: Runs `../../tests/tst-dlopen .libs/pam_securetty.so`.
- **Dependencies**: Built shared object in `.libs`, shared test harness script.
- **Integration role**: Verifies module can be dynamically loaded.
- **Risks**: Only checks loadability, not policy correctness or edge-case behavior.
- **Study notes**: Useful as ABI/build sanity check; functional behavior must be validated by higher-level tests/config-driven integration tests.

