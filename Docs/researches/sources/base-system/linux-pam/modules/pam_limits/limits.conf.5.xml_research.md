# Research: sources/base-system/linux-pam/modules/pam_limits/limits.conf.5.xml

Source group: `group-003733-52f151468db1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/linux-pam/modules/pam_limits/README.xml`
- **Purpose**: DocBook wrapper that assembles a short module README from existing manpage fragments.
- **Important symbols/config**: Uses XInclude pointers into `pam_limits.8.xml` (`name`, `description`, `options`) and `limits.conf.5.xml` (`examples`).
- **Dependencies**: DocBook/XInclude toolchain; referenced XML IDs must stay stable.
- **Integration role**: Built by Meson into `README.html`, then converted to installed module text docs.
- **Risks**: Fragile to XML ID renames/removals in source manpages.
- **Study notes**: Treat as composition glue, not authoritative content source.

## `sources/base-system/linux-pam/modules/pam_limits/limits.conf`
- **Purpose**: Shipped sample/default config template for PAM session limits.
- **Important symbols/config**: Core grammar `<domain> <type> <item> <value>`, domain forms (`user`, `@group`, `*`, `%`), and example entries.
- **Dependencies**: Parsed by `pam_limits.so`; intended location `/etc/security/limits.conf`.
- **Integration role**: Installed via build system into vendor/security config dir; baseline for admins.
- **Risks**: Comment text is simplified vs full manpage (e.g., range matching nuances, `nonewprivs` in sample comments may lag docs).
- **Study notes**: Use with `limits.conf.5.xml` as the normative syntax reference.

## `sources/base-system/linux-pam/modules/pam_limits/limits.conf.5.xml`
- **Purpose**: Full manpage/spec for `limits.conf` syntax and semantics.
- **Important symbols/config**:  
  - Domain matching: user/group, `*`, `%`, `%group`, `%:gid`, UID/GID ranges.  
  - Types: `soft`, `hard`, `-` (both).  
  - Items: RLIMIT-backed fields plus `maxlogins`, `maxsyslogins`, `priority`, `nonewprivs`.
- **Dependencies**: Linux-PAM docs pipeline.
- **Integration role**: Generates `limits.conf(5)` and feeds README examples via XInclude.
- **Risks**: Explicitly documents `maxlogins` race under concurrent login attempts; out-of-range values may be rejected and can deny login depending on PAM control flags.
- **Study notes**: This file is the best behavioral contract for parser/priority expectations.

## `sources/base-system/linux-pam/modules/pam_limits/meson.build`
- **Purpose**: Shared per-module build/install logic; this directory’s behavior is selected by `module == 'pam_limits'`.
- **Important symbols/config**:
  - Adds `-DLIMITS_FILE_DIR=".../limits.d"` compile flag.
  - Adds `logind_dep` for session counting integration.
  - Exports docs/man targets: `pam_limits.8`, `limits.conf.5`, README conversion pipeline.
  - Installs `limits.conf` and creates empty `limits.d`.
  - Applies linker version script `module.map`.
- **Dependencies**: `libpam_internal_dep`, `libpam_dep`, logind/systemd-compat, xmllint/xsltproc/doc stylesheets.
- **Integration role**: Defines runtime config paths embedded into `pam_limits.c` and installs module/docs/config artifacts.
- **Risks**: Build-time path/config macros directly affect runtime discovery behavior; doc generation depends on strict XML validity.

## `sources/base-system/linux-pam/modules/pam_limits/module.map`
- **Purpose**: Symbol visibility policy for shared module.
- **Important symbols/config**: Exports only `pam_sm_open_session` and `pam_sm_close_session`; everything else local.
- **Dependencies**: Used by linker via `--version-script`.
- **Integration role**: Enforces PAM ABI surface and hides internal helpers.
- **Risks**: Missing exported PAM entrypoints would make module unloadable; current map matches session-only module type.

## `sources/base-system/linux-pam/modules/pam_limits/pam_limits.8.xml`
- **Purpose**: Manpage for `pam_limits.so` module behavior and options.
- **Important symbols/config**: Options `conf=`, `debug`, `set_all`, `utmp_early`, `noaudit`; session-only type; return codes and file locations.
- **Dependencies**: Conditional doc text for vendor config directory builds.
- **Integration role**: User/admin-facing contract for PAM stack configuration.
- **Risks**: Notes two operational hazards: module is not for multithreaded callers, and `set_all` is discouraged with systemd PID 1 limits.
- **Study notes**: Map directly to `_pam_parse()` flags and control flow in `pam_limits.c`.

## `sources/base-system/linux-pam/modules/pam_limits/pam_limits.c`
- **Purpose**: Implements PAM session module that parses limit configs and applies `setrlimit`, `setpriority`, login-count checks, and optional `PR_SET_NO_NEW_PRIVS`.
- **Important symbols/config**:
  - Core state: `struct pam_limit_s`, per-resource `user_limits_struct`.
  - Source precedence constants: `LIMITS_DEF_USER ... LIMITS_DEF_NONE`.
  - Main flow: `_pam_parse` → `init_limits` → `parse_config_file`(+`limits.d`) → `setup_limits`.
  - Config discovery: `LIMITS_FILE`, optional vendor fallback, globbing `limits.d/*.conf`.
  - Login accounting backends: logind (`sd-login`) or utmp fallback.
- **Dependencies**: PAM APIs (`pam_modutil`, `pam_ext`), libc/system calls, optional `libaudit`, optional systemd/elogind headers/libs.
- **Integration role**: `pam_sm_open_session` is the enforcement point in PAM session stacks; `pam_sm_close_session` is no-op.
- **Risks**:
  - Concurrent login race for max-login limits (documented behavior).
  - `set_all` parser depends on `/proc/1/limits` text layout; potentially brittle.
  - `%`/group handling includes edge paths (e.g., `%group` only meaningful for maxlogin-style limits).
  - `<domain> -` with missing item/value causes early `PAM_IGNORE` (intentional but easy to misconfigure).
  - Potential null-deref risk: `%:gid` path assumes `pam_modutil_getgrgid()` succeeded before `grp->gr_name`.
  - Minor cleanup bug risk: `read_limits_dir()` has a likely typo guard (`VENDOR_ACCESS_CONF_GLOB`) in an error branch.
- **Study notes**:
  - Precedence is numeric and non-obvious: lower source ID wins (user > group > wildcard/default > kernel baseline).
  - `nofile=unlimited` is remapped to `/proc/sys/fs/nr_open`.
  - Root (`uid=0`) skips login-count enforcement but still gets resource/priority/nonewprivs handling.

## `sources/base-system/linux-pam/modules/pam_limits/tst-pam_limits`
- **Purpose**: Minimal shell smoke test to `dlopen` the built module.
- **Important symbols/config**: Calls `../../tests/tst-dlopen .libs/pam_limits.so`.
- **Dependencies**: Test helper binary/script and libtool-style `.libs` output layout.
- **Integration role**: Lightweight loadability check outside/alongside main test harness.
- **Risks**: Hardcoded relative path/build layout assumptions; less portable than Meson-native tests.

