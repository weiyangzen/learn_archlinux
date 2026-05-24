## `sources/base-system/sudo/configure` (chunk `00002/00005`)

### Purpose
This chunk is the core Autoconf/Libtool platform probe section for `sudo` build configuration. It determines toolchain capabilities, shared/static library behavior, dynamic loader semantics, and OS-specific linker/loader flags before finalizing sudo plugin/install-related variables.

### Important symbols and configuration
- Tool discovery and fallbacks:
  - `NM`, `OBJDUMP`, `DLLTOOL`, `RANLIB`, `AR`, `STRIP`, `FILECMD`, `AWK`, `MANIFEST_TOOL`, `DSYMUTIL`, `NMEDIT`, `LIPO`, `OTOOL`, `OTOOL64`.
  - Repeated `ac_cv_*` caches and cross-tool warnings (`using cross tools not prefixed with host triplet`).
- Libtool capability state:
  - `lt_cv_nm_interface`, `lt_cv_sys_global_symbol_pipe`, `lt_cv_deplibs_check_method`.
  - `archive_cmds`, `archive_expsym_cmds`, `module_cmds`, `hardcode_*`, `runpath_var`, `whole_archive_flag_spec`.
  - `enable_shared`, `enable_static`, `pic_mode`, `enable_fast_install`, `can_build_shared`.
- Dynamic loading and dlopen:
  - `lt_cv_dlopen`, `lt_cv_dlopen_libs`, `enable_dlopen`, `enable_dlopen_self`, `enable_dlopen_self_static`.
- Sysroot and command limits:
  - `with_sysroot` -> `lt_sysroot`, `lt_cv_sys_max_cmd_len`.
- Sudo-specific knobs near tail:
  - AIX plugin path handling (`sudoers.a(sudoers.so)`, `sudo_noexec.a(...)`, `sudo_intercept.a(...)`).
  - `--with-libtool`, `--enable-intercept`, `--with-noexec`.
  - If `enable_shared=no`: forces `enable_intercept=no`, `with_noexec=no`, `enable_dlopen=no`, and `LT_LDFLAGS=-static`.
  - Utility/path probes: `SHA1SUM`, `UNAMEPROG`, `TRPROG`, `GROFFPROG`, `MANDOCPROG`, `NROFFPROG`, `MANTYPE`.
  - Host cache safety: aborts if cached host differs (`sudo_cv_prev_host`).

### Dependencies
- External build tools: binutils, compiler driver, `file`, `dd`, `sed`, `awk`, `grep`, `expr`, `sort`, `uniq`, `cmp`, platform-specific tools (`dumpbin`, Apple tooling, manifest tool).
- System/ABI detection via `$host`, `$host_os`, `$host_cpu`, `$build_os`.
- Libtool/autoconf-generated helper functions and cached probe variables.

### Integration role
This chunk is the compatibility and policy gate before actual sudo feature compilation. It translates platform/toolchain reality into:
- linker/compiler flags,
- shared library strategy,
- plugin loading model,
- install-time artifact paths/names,
- and whether intercept/noexec plugins are feasible.

### Risks
- Extremely branch-heavy OS logic can silently mis-detect uncommon toolchains/targets.
- Cross-compilation probes may pass with fallback tools but produce wrong runtime/link behavior.
- Cache reuse across hosts is guarded, but stale partial cache values can still skew probes if not cleaned.
- `enable_shared=no` has major behavior impact (disables intercept/noexec/dlopen); easy to miss.
- Large generated script sections are duplicated/repeated; manual edits are fragile and should be done in `configure.ac`/m4 sources instead.

### Study notes
- Treat this as generated output; trace intent upstream in `configure.ac` and Libtool macros.
- For sudo behavior changes, focus on:
  - the `enable_shared`/`enable_dlopen` interactions,
  - AIX plugin path rewrites,
  - and manpage tool selection (`MANTYPE`).
- Next chunk likely continues platform auth checks (AIX/Solaris/PAM/LAM paths) and feature defines; that is where runtime auth behavior decisions become clearer.
