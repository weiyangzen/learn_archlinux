# Research: sources/base-system/linux-pam/modules/pam_exec/pam_exec.8.xml

Source group: `group-003723-8b2fb6dd4478`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/modules/pam_exec/README.xml`
- **Purpose:** DocBook article wrapper that assembles module README content from manpage fragments.
- **Important symbols/config:** Uses `xi:include` + `xpointer(id(...))` to pull `name`, `description`, `options`, `examples`, and `author` sections from `pam_exec.8.xml`.
- **Dependencies:** DocBook/XInclude processing in build tooling (`xmllint`, `xsltproc` from Meson flow).
- **Integration role:** Keeps README and manpage content synchronized by reusing the same canonical XML sections.
- **Risks:** Broken IDs or missing included file sections will fail doc generation.
- **Study notes:** Validate that referenced IDs in `pam_exec.8.xml` remain stable during doc edits.

### `sources/base-system/linux-pam/modules/pam_exec/meson.build`
- **Purpose:** Generic per-module build recipe used in each module directory; for this directory it builds `pam_exec`.
- **Important symbols/config:**  
  - `module = fs.name(meson.current_source_dir())` -> here `pam_exec`.  
  - `pam_module_src` defaults to `pam_exec.c`.  
  - Link version script: `module.map` via `-Wl,--version-script=...`.  
  - Man/doc pipeline validates XML (`xmllint`) and renders man/README (`xsltproc`), then emits module text doc.
- **Dependencies:** Core module deps here are `libpam_internal_dep`, `libpam_dep`; test harness binaries (`tst_dlopen`, optional retval tests). Many conditional blocks are for other modules and are inactive for `pam_exec`.
- **Integration role:** Produces/installes `pam_exec.so`, generated docs, and module tests in the unified Linux-PAM build.
- **Risks:** Since this file is shared-pattern style, edits can unintentionally affect many modules if copied/changed broadly; doc generation hard-fails on XML schema/include issues.
- **Study notes:** For `pam_exec` specifically, focus on default path (no extra helpers/config files) plus test registration and `module.map` export control.

### `sources/base-system/linux-pam/modules/pam_exec/module.map`
- **Purpose:** ELF symbol version/export map for the shared PAM module.
- **Important symbols/config:** Exports only PAM entry points: `pam_sm_authenticate`, `pam_sm_setcred`, `pam_sm_chauthtok`, `pam_sm_acct_mgmt`, `pam_sm_open_session`, `pam_sm_close_session`; `local: *;` hides all else.
- **Dependencies:** Consumed by linker through Meson `link_args`.
- **Integration role:** Enforces minimal ABI surface expected by PAM loader.
- **Risks:** Missing/extra symbol exports break module loading or leak unintended ABI.
- **Study notes:** Keep in sync with implemented `pam_sm_*` functions in `pam_exec.c`.

### `sources/base-system/linux-pam/modules/pam_exec/pam_exec.8.xml`
- **Purpose:** Canonical manpage for `pam_exec.so` behavior and options.
- **Important symbols/config:** Documents options `debug`, `expose_authtok`, `seteuid`, `quiet`, `quiet_log`, `stdout`, `log=file`, `type=type`; module types; return codes; example PAM rule.
- **Dependencies:** Referenced by `README.xml` (XInclude) and rendered by Meson doc targets.
- **Integration role:** Operator-facing contract for configuring runtime behavior in `pam.conf`/`pam.d`.
- **Risks:** Must stay aligned with code semantics (especially option parsing, return paths, and security caveats).
- **Study notes:** Notable security note already present: child command receives PAM environment, which may be user-influenced.

### `sources/base-system/linux-pam/modules/pam_exec/pam_exec.c`
- **Purpose:** PAM module implementation that executes an external command during auth/account/password/session hooks.
- **Important symbols/config:**  
  - Core function: `call_exec(pam_type, pamh, argc, argv)`.  
  - Entry points: `pam_sm_authenticate`, `pam_sm_chauthtok`, `pam_sm_acct_mgmt`, `pam_sm_open_session`, `pam_sm_close_session`; `pam_sm_setcred` returns `PAM_IGNORE`.  
  - Options parsed from argv: `debug`, `stdout`, `log=`, `type=`, `seteuid`, `quiet`, `quiet_log`, `expose_authtok`.  
  - Environment export: PAM env + `PAM_SERVICE`, `PAM_USER`, `PAM_TTY`, `PAM_RHOST`, `PAM_RUSER`, and `PAM_TYPE`.
- **Dependencies:** PAM APIs (`pam_get_user`, `pam_get_item`, `pam_prompt`, `pam_getenvlist`, messaging/syslog helpers), libc/process APIs (`fork`, `execve`, `waitpid`, `dup2`, `pipe`, `setuid`, `setsid`).
- **Integration role:** Lets PAM stacks trigger arbitrary helper commands with controlled IO and status propagation.
- **Risks:**  
  - `execve` is used directly; command must be an executable path (no `PATH` lookup), so non-path command tokens fail at runtime.  
  - Exported environment is user-influenceable; called programs must sanitize/defend accordingly.  
  - `expose_authtok` intentionally sends password on stdin to child; sensitive and should be narrowly used.  
  - Assumes `pam_getenvlist()` returns a usable list; robustness depends on PAM library guarantees.
- **Study notes:** Review parent/child FD choreography (`move_fd_to_non_stdio`, sanitize helper fds, stdout relay) and signal handling (`SIGCHLD` reset/restore) for failure-mode correctness.

### `sources/base-system/linux-pam/modules/pam_exec/tst-pam_exec`
- **Purpose:** Minimal shell test wrapper for loadability.
- **Important symbols/config:** Runs `../../tests/tst-dlopen .libs/pam_exec.so`.
- **Dependencies:** Relies on shared test utility `tst-dlopen` and built module location.
- **Integration role:** Smoke test ensuring module `.so` can be dynamically loaded.
- **Risks:** Only tests `dlopen`; does not validate runtime option/exec behavior.
- **Study notes:** Pair with any `tst-pam_exec-retval`/functional tests (if added) for behavior coverage beyond load success.

