# Research: sources/base-system/linux-pam/modules/pam_mkhomedir/tst-pam_mkhomedir-retval.c

Source group: `group-003738-e27585db89a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/modules/pam_mkhomedir/README.xml`
- **Purpose:** DocBook wrapper that assembles module README content by XIncluding sections from `pam_mkhomedir.8.xml`.
- **Important symbols/configuration:** Uses `xi:include` + `xpointer(id(...))` for `name`, `description`, `examples`, `author`.
- **Dependencies:** DocBook/XInclude toolchain (`xmllint`, `xsltproc`) during build/docs generation.
- **Integration role:** Keeps README synchronized with manpage source, avoiding duplicated prose.
- **Risks:** If XML IDs in `pam_mkhomedir.8.xml` change, includes break silently at doc build time.
- **Study notes:** This file is composition-only; substantive behavior docs live in `pam_mkhomedir.8.xml`.

### `sources/base-system/linux-pam/modules/pam_mkhomedir/meson.build`
- **Purpose:** Per-module Meson build script template used by many PAM modules; this instance builds `pam_mkhomedir` artifacts.
- **Important symbols/configuration:**  
  - `module = fs.name(meson.current_source_dir())` drives module-specific branches.  
  - For `pam_mkhomedir`: adds `-DMKHOMEDIR_HELPER="<sbindir>/mkhomedir_helper"`.  
  - Exports symbol versioning via `module.map` using `-Wl,--version-script=...`.  
  - Generates manpages and README text from XML.
- **Dependencies:** Core deps `libpam_internal_dep`, `libpam_dep`; `pam_mkhomedir` helper executable links those same libs. Build-time tooling: `xmllint`, `xsltproc`.
- **Integration role:** Produces `pam_mkhomedir.so`, installs `mkhomedir_helper`, installs docs/manpages, and wires module tests (`dlopen`, optional retval test binary).
- **Risks:**  
  - Incorrect `MKHOMEDIR_HELPER` path at compile/install time breaks runtime exec in module.  
  - Version-script mismatch can hide required exported PAM entrypoints.  
  - Generic script complexity increases maintenance risk across modules.
- **Study notes:** Key `pam_mkhomedir` touchpoints are the compile define, `mkhomedir_helper` executable block, and manpage additions for `mkhomedir_helper.8`.

### `sources/base-system/linux-pam/modules/pam_mkhomedir/mkhomedir_helper.8.xml`
- **Purpose:** Manpage for privileged helper binary that creates/populates user home dirs.
- **Important symbols/configuration:** CLI synopsis: `mkhomedir_helper user [umask [path-to-skel [home_mode [path-to-vendor-skel]]]]`.
- **Dependencies:** Documents runtime coupling to `pam_mkhomedir`.
- **Integration role:** Explains the security model: helper is separated to support SELinux domain transition when creating home content.
- **Risks:** XML synopsis nesting is visually hard to read and easy to break; defaults and vendor-skel precedence must stay aligned with C implementation.
- **Study notes:** Explicitly states non-destructive behavior: existing home dirs are untouched.

### `sources/base-system/linux-pam/modules/pam_mkhomedir/mkhomedir_helper.c`
- **Purpose:** Standalone helper that creates missing home directories and copies skeleton content.
- **Important symbols/configuration:**  
  - Globals: `u_mask` default `0022`, `skeldir` default `/etc/skel`.  
  - Core funcs: `create_homedir`, `copy_entry`, `create_homedir_helper`, `make_parent_dirs`.  
  - Inputs: `user`, optional `umask`, `skeldir`, `home_mode`, `vendordir`.
- **Dependencies:** POSIX FS/syscall APIs (`openat`, `mkdirat`, `fchownat`, `symlinkat`, `readlink`, etc.), PAM utility APIs (`pam_asprintf`, `pam_modutil_read/write`, `pam_syslog`), NSS (`getpwnam`).
- **Integration role:** Invoked by `pam_mkhomedir.so` via `execve`; performs privileged filesystem operations outside PAM process.
- **Risks:**  
  - Uses `strtoul` parsing for mode/umask with limited semantic validation.  
  - Copy logic ignores non-regular special files (intentional, but may surprise admins).  
  - Recursive copy and directory creation can fail partially; returns PAM errors but may leave partially populated trees.  
  - Mutates `_homedir` temporarily via `*cp = '\0'`; caller must pass mutable string.
- **Study notes:** Security-conscious design uses `openat`/`O_NOFOLLOW`/`AT_SYMLINK_NOFOLLOW` patterns to reduce symlink traversal risk.

### `sources/base-system/linux-pam/modules/pam_mkhomedir/module.map`
- **Purpose:** Linker version script controlling exported symbols from `pam_mkhomedir.so`.
- **Important symbols/configuration:** Exports only `pam_sm_open_session` and `pam_sm_close_session`; marks all others local.
- **Dependencies:** Consumed by linker via Meson `-Wl,--version-script`.
- **Integration role:** Ensures PAM loader sees only required entrypoints and internal helpers stay hidden.
- **Risks:** Missing required exports would make module unloadable/inoperable.
- **Study notes:** Confirms module is session-only in ABI surface.

### `sources/base-system/linux-pam/modules/pam_mkhomedir/pam_mkhomedir.8.xml`
- **Purpose:** Main module manpage: behavior, options, return values, and PAM stack example.
- **Important symbols/configuration:** Options `silent`, `debug`, `umask=`, `skel=`; documents `HOME_MODE`/`UMASK` fallback from `/etc/login.defs`; conditional vendor skeleton note (`with_vendordir`).
- **Dependencies:** PAM session stack and optional central identity systems (LDAP/NIS/Kerberos) in conceptual usage.
- **Integration role:** Operational contract for admins configuring `pam.d`.
- **Risks:** Return value text says “Environment variables were set” for `PAM_SUCCESS`, which appears copy/paste-inaccurate for this module.
- **Study notes:** Declares non-removal semantics: created home is not removed on logout.

### `sources/base-system/linux-pam/modules/pam_mkhomedir/pam_mkhomedir.c`
- **Purpose:** PAM session module that detects missing home directory and delegates creation to helper.
- **Important symbols/configuration:**  
  - Parse flags in `_pam_parse`: `silent`, `debug`, `umask=`, `skel=`.  
  - Fallback config constants: `LOGIN_DEFS`, `UMASK_DEFAULT`, `SKELDIR`, optional `VENDOR_SKELDIR`.  
  - Main entrypoints: `pam_sm_open_session`, `pam_sm_close_session`.
- **Dependencies:** PAM module API, PAM util helpers (`pam_modutil_search_key`, `pam_modutil_getpwnam`, fd sanitization), process control (`fork`, `execve`, `waitpid`, `sigaction`).
- **Integration role:** In session-open path, resolves user/home, short-circuits if home exists, otherwise runs `MKHOMEDIR_HELPER` with computed args and maps helper exit status to PAM return code.
- **Risks:**  
  - Runtime hard dependency on helper binary path compiled by Meson macro.  
  - Uses external `/etc/login.defs`; malformed values could affect mode calculation.  
  - Fork/exec path in PAM session hook can add latency/failure modes at login.
- **Study notes:** SIGCHLD handler is temporarily reset around child execution to avoid unexpected app signal behavior.

### `sources/base-system/linux-pam/modules/pam_mkhomedir/tst-pam_mkhomedir`
- **Purpose:** Minimal shell test wrapper to validate module shared object can be `dlopen`’d.
- **Important symbols/configuration:** Calls `../../tests/tst-dlopen .libs/pam_mkhomedir.so`.
- **Dependencies:** Build tree `.libs` layout and shared test utility `tst-dlopen`.
- **Integration role:** Smoke test for loadability/link integrity.
- **Risks:** Narrow coverage; does not validate functional home creation paths.
- **Study notes:** Complements (not replaces) retval test.

### `sources/base-system/linux-pam/modules/pam_mkhomedir/tst-pam_mkhomedir-retval.c`
- **Purpose:** Regression test for expected PAM return codes from module calls.
- **Important symbols/configuration:**  
  - `MODULE_NAME`, `TEST_NAME`, generated service file `${TEST_NAME}.service`.  
  - Exercises unknown-user paths (`""`, `":"`) and success path for current effective user with existing home.
- **Dependencies:** PAM application API (`pam_start_confdir`, `pam_open_session`, etc.), local module `.so` path via `LTDIR`, test assertion framework.
- **Integration role:** Verifies module wiring in a synthetic PAM stack and checks session return semantics (`PAM_USER_UNKNOWN`, `PAM_SUCCESS`).
- **Risks:**  
  - Success case depends on environment/user account state; conditionally skipped if prerequisites fail.  
  - Does not test actual directory creation because it targets existing-home scenario.
- **Study notes:** Non-session PAM phases are expected to return `PAM_MODULE_UNKNOWN` since module only implements session hooks.

